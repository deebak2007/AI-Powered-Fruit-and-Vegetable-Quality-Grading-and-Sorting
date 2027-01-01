"""Predict tomato grade from an image, video, or webcam."""
import argparse
from ultralytics import YOLO

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--weights", required=True)
    p.add_argument("--source", default="0")
    p.add_argument("--conf", type=float, default=0.25)
    a = p.parse_args()
    source = int(a.source) if a.source.isdigit() else a.source
    model = YOLO(a.weights)
    for r in model.predict(source=source, conf=a.conf, show=True, save=True):
        if r.probs is not None:
            i = int(r.probs.top1)
            print(f"Grade: {r.names[i]} ({float(r.probs.top1conf):.1%})")
        elif r.boxes is not None and len(r.boxes):
            for b in r.boxes:
                i, c = int(b.cls[0]), float(b.conf[0])
                print(f"Grade: {r.names[i]} ({c:.1%})")
        else:
            print("No prediction found.")

if __name__ == "__main__":
    main()
