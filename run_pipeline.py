# run_pipeline.py
import cv2
import json
import os

from detect_components import detect_components
from detect_terminals import detect_terminals
from wire_skeleton import extract_skeleton
from build_graph import build_graph
from netlist_generator import generate_spice_netlist

def run_pipeline(image_path, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)

    img = cv2.imread(image_path)
    assert img is not None, "Image not found"

    components = detect_components(img)
    terminals = [detect_terminals( component) for component in components]
    skeleton = extract_skeleton(img)
    graph = build_graph(components, terminals, skeleton)
    
    #debug
    print(">>> components:", len(components))
    print(">>> terminals:", sum(len(t) for t in terminals))
    #print(">>> skeleton nonzero:", skeleton.sum())
    print("skeleton sum =", skeleton.sum())
    #print("unique skeleton values =", np.unique(skeleton))


    json_path = os.path.join(output_dir, "circuit_graph.json")
    with open(json_path, "w") as f:
        json.dump(graph, f, indent=4)

    netlist = generate_spice_netlist(graph)
    with open(os.path.join(output_dir, "circuit.spice"), "w") as f:
        f.write("\n".join(netlist))

    print("DONE → graph + spice")

if __name__ == "__main__":
    run_pipeline("sample_circuits\circuit_147.jpg")