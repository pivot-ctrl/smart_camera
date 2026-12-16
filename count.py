import cv2
import pandas as pd
from datetime import datetime
from ultralytics import YOLO
model = YOLO("yolov8n.pt")
camera = cv2.VideoCapture(0)
rows = []
while True:
    ok,frame = camera.read()
    if not ok:
        break
    results = model.track(frame,persist=True)
    boxes = results[0].boxes
    if boxes.id is not None:
        for box_id,cls in zip(boxes.id,boxes.cls):
            rows.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "id": int(box_id),
                "object": model.names[int(cls)]
            })
    annotated=results[0].plot()
    cv2.imshow("Smart Camera",annotated)
    if cv2.waitKey(1)==ord('q'):
        break
camera.release()
cv2.destroyAllWindows()
table = pd.DataFrame(rows)
table.to_csv("detection.csv",index=False)
print(table)

    