# netlist_generator.py
from collections import defaultdict

CLASS_PREFIX = {
    "Resistor":"R", "Capacitor":"C", "Inductor":"L",
    "V-DC":"V", "V-AC":"V", "I-DC":"I", "I-AC":"I",
    "BJT-NPN":"Q", "BJT-PNP":"Q",
    "MOSFET-N":"M", "MOSFET-P":"M",
    "Zener Diode":"D", "Diode":"D",
    "GND":"0",
    "Wire Crossover": None
}

def generate_spice_netlist(graph_json):
    comps = graph_json.get("components", [])
    nets = graph_json.get("nets", [])

    # ----------------------------------------------------------
    # 1) Build terminal -> net mapping from nets[]
    # ----------------------------------------------------------
    term_to_net = {}
    for net in nets:
        nid = net["net_id"]
        for t in net["terminals"]:
            cid = t["component_id"]
            tid = t["terminal_id"]
            term_to_net[(cid, tid)] = nid

    # ----------------------------------------------------------
    # 2) Assign printed net names (N1, N2, ... 0 for ground)
    # ----------------------------------------------------------
    net_name = {}
    next_net_id = 1

    for net in nets:
        nid = net["net_id"]
        # Detect GND nets by checking if any terminal belongs to GND symbol
        has_gnd = False
        for t in net["terminals"]:
            cid = t["component_id"]
            cname = next(c["class_name"] for c in comps if c["component_id"] == cid)
            if "GND" in cname.upper():
                has_gnd = True
                break

        if has_gnd:
            net_name[nid] = "0"
        else:
            net_name[nid] = f"N{next_net_id}"
            next_net_id += 1

    # ----------------------------------------------------------
    # 3) For terminals NOT in any net, create a FLOATING net
    # ----------------------------------------------------------
    for comp in comps:
        cid = comp["component_id"]
        for tid in comp["terminals"]:
            key = (cid, tid)
            if key not in term_to_net:
                # Create floating net
                floating_id = f"F{next_net_id}"
                term_to_net[key] = floating_id
                net_name[floating_id] = f"N{next_net_id}"
                next_net_id += 1

    # ----------------------------------------------------------
    # 4) Build SPICE elements
    # ----------------------------------------------------------
    prefix_count = defaultdict(int)
    lines = ["* AUTO-GENERATED SPICE NETLIST"]

    for comp in comps:
        cname = comp["class_name"]
        prefix = CLASS_PREFIX.get(cname, "X")
        if prefix is None:
            continue  # skip wire crossovers

        prefix_count[prefix] += 1
        label = f"{prefix}{prefix_count[prefix]}"

        cid = comp["component_id"]

        # All terminals for this component
        nets_for_component = []
        for tid in comp["terminals"]:
            nid = term_to_net[(cid, tid)]
            nets_for_component.append(net_name[nid])

        # SORT by terminal id (to keep consistent N1 N2 order)
        nets_for_component = sorted(nets_for_component)

        # Create SPICE line
        line = " ".join([label] + nets_for_component)
        lines.append(line)

    lines.append(".end")
    return lines
