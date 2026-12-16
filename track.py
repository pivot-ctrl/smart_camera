import cv2
from ultralytics import YOLO
model = YOLO("yolov8n.pt")
camera = cv2.VideoCapture(0)
while True:
    ok , frame = camera.read()
    if not ok:
        break
    results = model.track(frame,persist=True)
    annotated=results[0].plot()
    cv2.imshow("Smart Camera",annotated)
    if cv2.waitKey(1) == ord('q'):
        break
camera.release()
cv2.destroyAllWindows()