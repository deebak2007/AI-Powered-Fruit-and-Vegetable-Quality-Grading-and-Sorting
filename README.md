# AI-Based Automated Tomato Grading and Sorting Conveyor

A starter repository for a mechatronics project combining a conveyor with YOLOv8 tomato grading.

**Honest project status:** The conveyor and AI grading were demonstrated as working stages. The IR sensor/servo physical sorting integration and computer-to-ESP32 grade communication are still pending. This starter ZIP does not include the team's original Python code, dataset, or trained `best.pt` weights.

## Architecture
- ESP32 + NEMA 17 + TB6600: conveyor drive
- Two cameras: capture tomato views
- YOLOv8: classify Grade A, Grade B, Grade C
- Planned: two E18-D80NK sensors and two SG90 servos for diversion

## Install
Python 3.9+ recommended (3.10/3.11 preferred).

```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
Linux/macOS:
```bash
source .venv/bin/activate
```
Then:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Dataset and training
Choose the training script matching the model type you actually use.

### YOLO object detection (bounding boxes)
Dataset layout:
```text
Dataset/detect/
  images/train/  images/val/  images/test/
  labels/train/  labels/val/  labels/test/
```
YOLO label rows: `class_id x_center y_center width height` with normalized coordinates. IDs: 0 Grade_A, 1 Grade_B, 2 Grade_C.
Edit `Dataset/detect_data.yaml`, then:
```bash
python AI_Model/train_detect.py --data Dataset/detect_data.yaml --epochs 50 --imgsz 640
```
Weights are usually saved at `runs/detect/tomato_grading/weights/best.pt`.

### YOLO image classification (one grade per whole image)
Dataset layout:
```text
Dataset/classify/
  train/Grade_A/  train/Grade_B/  train/Grade_C/
  val/Grade_A/    val/Grade_B/    val/Grade_C/
```
Train:
```bash
python AI_Model/train_classify.py --data Dataset/classify --epochs 50 --imgsz 224
```
Weights are usually saved at `runs/classify/tomato_grading/weights/best.pt`.

## Inference
After training, create `AI_Model/weights/` and place your weights there:
```bash
python AI_Model/predict.py --weights AI_Model/weights/best.pt --source path/to/tomato.jpg
```
Webcam:
```bash
python AI_Model/predict.py --weights AI_Model/weights/best.pt --source 0
```
Two independent cameras:
```bash
python AI_Model/camera_detection.py --weights AI_Model/weights/best.pt --cam1 0 --cam2 1
```
Press `q` to quit. Camera indexes may need changing. The two-camera example processes views independently; it does not fuse them or track one tomato across frames.

## ESP32 conveyor
Open `ESP32/conveyor_control/conveyor_control.ino` in Arduino IDE. Example pinout:
- GPIO18 -> TB6600 PUL+
- GPIO19 -> TB6600 DIR+
- ESP32 GND -> PUL- and DIR- (common-cathode wiring)

The 400 µs pulse intervals are a prior test starting point, not a universal setting. Confirm motor coil pairs, driver current setting and signal compatibility. Never connect 24 V to ESP32. Turn power off before changing motor/driver wiring; never connect/disconnect the stepper while driver is powered.

## Sorting scaffold
`ESP32/sorting_control/sorting_control.ino` only reads the planned sensor inputs and prints detections. It does not operate servos or synchronise grades to tomatoes. Planned pins: IR1 GPIO32, IR2 GPIO33, servo1 GPIO25, servo2 GPIO26. Verify the exact sensor output type; do not apply 5 V logic to ESP32 GPIO. Power servos from a suitable regulated 5 V supply with common ground; do not route servo current through breadboard rails. Avoid connecting external 5 V to ESP32 5V/VIN while USB powers the board unless the board supports that power arrangement.

## Push to GitHub
Create an empty GitHub repository, extract this ZIP, open a terminal in the extracted folder:
```bash
git init
git add .
git commit -m "Initial tomato grading conveyor project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AI-Tomato-Grading-and-Sorting.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.

## Notes
- No trained model or dataset is included. Add your own.
- Do not upload secrets or private data.
- Use Git LFS or model hosting for large `.pt` files if needed.
- Do not describe physical sorting as complete until sensors, servos and grade-to-tomato synchronisation are integrated and tested.
