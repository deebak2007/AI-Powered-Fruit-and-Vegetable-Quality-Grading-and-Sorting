"""Run two independent camera streams through one YOLOv8 model."""
import argparse
import cv2
from ultralytics import YOLO

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--weights", required=True)
    p.add_argument("--cam1", type=int, default=0)
    p.add_argument("--cam2", type=int, default=1)
    a = p.parse_args()
    model = YOLO(a.weights)
    c1, c2 = cv2.VideoCapture(a.cam1), cv2.VideoCapture(a.cam2)
    if not c1.isOpened() or not c2.isOpened():
        c1.release(); c2.release()
        raise RuntimeError("Could not open both cameras; check indexes and connections.")
    try:
        while True:
            ok1, f1 = c1.read()
            ok2, f2 = c2.read()
            if ok1:
                r = model.predict(f1, verbose=False)[0]
                cv2.imshow("Camera 1", r.plot())
            if ok2:
                r = model.predict(f2, verbose=False)[0]
                cv2.imshow("Camera 2", r.plot())
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        c1.release(); c2.release(); cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
