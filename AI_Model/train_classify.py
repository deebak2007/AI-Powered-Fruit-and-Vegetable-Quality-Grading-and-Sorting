"""Train YOLOv8 image classification model."""
import argparse
from ultralytics import YOLO

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", default="Dataset/classify")
    p.add_argument("--model", default="yolov8n-cls.pt")
    p.add_argument("--epochs", type=int, default=50)
    p.add_argument("--imgsz", type=int, default=224)
    p.add_argument("--batch", type=int, default=16)
    a = p.parse_args()
    model = YOLO(a.model)
    model.train(data=a.data, epochs=a.epochs, imgsz=a.imgsz, batch=a.batch,
                project="runs/classify", name="tomato_grading")

if __name__ == "__main__":
    main()
