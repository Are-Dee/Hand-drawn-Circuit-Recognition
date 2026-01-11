# Hand-Drawn Circuits to SPICE Netlist

<img width="1306" height="380" alt="image" src="https://github.com/user-attachments/assets/b5969c9e-a433-4187-85f4-e5866fada0d5" />


## 📖 Overview
This project bridges the gap between analog sketching and digital simulation. It is a **hybrid Deep Learning and Heuristic pipeline** that automatically recognizes hand-drawn electrical circuit diagrams and converts them into simulation-ready **SPICE netlists**.

Traditional workflows require engineers to manually redraw concepts into schematic capture software—a labor-intensive bottleneck. This system digitizes sketches in real-time, allowing for immediate analysis in tools like KiCad, LTspice, or NGspice.

**Key Features:**
* **Hybrid Architecture:** Combines YOLOv8 for object detection with deterministic algorithms for topology extraction.
* **Edge AI Ready:** Optimized for NVIDIA Jetson Nano hardware.
* **High Accuracy:** Achieved **100% node-level connectivity** on test samples and >0.90 F1-score for component detection.
* **Standard Output:** Exports directly to `.net` (SPICE) format.

## 🛠️ Technical Pipeline

The system processes an input image through five distinct stages to generate a valid netlist:

1.  **Preprocessing:** Binarization and Gaussian blurring to clean the hand-drawn input.
2.  **Component Detection (YOLO):** Identifies symbols (Resistors, Capacitors, BJTs, Sources) using a custom-trained YOLO model.
3.  **Terminal Estimation (Heuristic):** Solves the "Invisible Feature" problem by mathematically predicting connection points based on bounding box geometry rather than visual detection.
4.  **Topology Extraction:** Uses **morphological thinning (skeletonization)** to reduce wires to single-pixel paths and analyzes pixel neighborhoods to identify electrical nodes.
5.  **SPICE Export:** Serializes the graph into a standard SPICE netlist (e.g., `R1 1 2 10k`).

### Why Heuristics?
We found that purely probabilistic models struggle to identify "terminals" (connection points) because they are implicit concepts in a sketch rather than visual objects. Our deterministic approach guarantees **topological consistency** (e.g., ensuring a BJT always has exactly 3 terminals).

## 📊 Performance

| Component Class | F1-Score | Notes |
| :--- | :--- | :--- |
| **Op-Amp** | 1.000 | Perfect detection due to distinct shape |
| **GND** | 0.991 | Near-perfect accuracy |
| **Diode** | 0.986 | |
| **Capacitor** | 0.961 | |
| **BJT-NPN** | 0.930 | |
| **Resistor** | 0.925 | |
| **Overall** | **>0.90** | |

*Most importantly, the system achieved **100% accuracy in node-level connectivity**, ensuring zero open or short circuits in the final output.*

### 🚀 Prerequisites
* Python 3.8+
* PyTorch (with CUDA support if using GPU)
* OpenCV
* Ultralytics (YOLOv8)
