from ultralytics import YOLO
from app.core.config import MODEL_PATH

model = YOLO(MODEL_PATH)

def predict(image):
    results = model(image, verbose=False)
    return results[0].boxes