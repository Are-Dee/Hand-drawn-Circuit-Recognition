# detect_components.py
from ultralytics import YOLO
import cv2

#DEBUG
# from ultralytics.nn.tasks import DetectionModel
# import torch.serialization

# torch.serialization.add_safe_globals([DetectionModel])

# Your class names
CLASS_NAMES = [
    "BJT-NPN", "BJT-PNP", "Capacitor", "Diode", "GND",
    "I-AC", "I-DC", "Inductor", "MOSFET-N", "MOSFET-P",
    "Op-Amp", "Resistor", "V-AC", "V-DC", "V-DC (one port)",
    "Wire Crossover", "Zener Diode"
]

model = YOLO("best.pt")   # ← use your trained YOLOv8 model

def detect_components(image):
    results = model.predict(image, imgsz=640)[0]

    components = []
    for i, box in enumerate(results.boxes):
        x1, y1, x2, y2 = map(float, box.xyxy[0])
        cls_id = int(box.cls)
        comp = {
            "component_id": i,
            "class_id": cls_id,
            "class_name": CLASS_NAMES[cls_id],
            "confidence": float(box.conf),
            "xyxy": [x1, y1, x2, y2]
        }
        components.append(comp)

    return components
