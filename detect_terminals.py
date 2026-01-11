# detect_terminals.py

def detect_terminals(component):
    x1, y1, x2, y2 = component["xyxy"]
    mid_y = (y1 + y2) / 2

    t1 = [x1, mid_y]
    t2 = [x2, mid_y]

    return [t1, t2]
