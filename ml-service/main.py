from fastapi import FastAPI, UploadFile, File
import os
from inference import MLInference
import shutil

app = FastAPI(title="Circular Economy ML Microservice")

# Model Paths
CLASSIFIER_PATH = r"E:\AMD\XGBoost Classifier.pkl"
REGRESSOR_PATH = r"E:\AMD\XGBoost Regressor.pkl"
YOLO_PATH = r"E:\AMD\YOLO\best"

# Initialize Inference Engine
engine = MLInference(CLASSIFIER_PATH, REGRESSOR_PATH, YOLO_PATH)

@app.get("/")
async def root():
    return {
        "message": "Circular Economy ML Service Running",
        "models_loaded": {
            "classifier": engine.classifier is not None,
            "regressor": engine.regressor is not None,
            "yolo": engine.yolo_model is not None
        }
    }

@app.post("/predict-health")
async def predict_health(data: dict):
    """
    Expects telemetry data as a dictionary.
    """
    prediction = engine.predict_health(data)
    return prediction

@app.post("/scan-component")
async def scan_component(file: UploadFile = File(...)):
    """
    Upload an image to detect components.
    """
    # Save temporary file for YOLO
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        detections = engine.detect_components(temp_path)
        return {"components": detections}
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
