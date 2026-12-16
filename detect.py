from ultralytics import YOLO
model=YOLO("yolov8n.pt")
results=model("test.webp")
results[0].save("result.jpg")
