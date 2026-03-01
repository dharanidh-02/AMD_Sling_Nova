import sys
import os
import pandas as pd

# Add the ml-service directory to path
sys.path.append(r"E:\AMD\ml-service")

from inference import MLInference

def test_model_loading():
    CLASSIFIER_PATH = r"E:\AMD\XGBoost Classifier.pkl"
    REGRESSOR_PATH = r"E:\AMD\XGBoost Regressor.pkl"
    YOLO_PATH = r"E:\AMD\YOLO\best"

    print("--- Testing Model Loading ---")
    engine = MLInference(CLASSIFIER_PATH, REGRESSOR_PATH, YOLO_PATH)
    
    print(f"Classifier loaded: {engine.classifier is not None}")
    print(f"Regressor loaded: {engine.regressor is not None}")
    print(f"YOLO loaded: {engine.yolo_model is not None}")

    if engine.classifier and engine.regressor:
        print("\n--- Testing Health Prediction ---")
        # Mock telemetry data matching expected XGBoost features
        # Note: We might need to know the exact feature names, but for now we'll try a dummy dict
        dummy_data = {
            "usage_hours": 1200,
            "voltage_avg": 220.5,
            "temp_avg": 45.0,
            "load_avg": 0.75,
            "vibration_std": 0.02
        }
        try:
            prediction = engine.predict_health(dummy_data)
            print(f"Prediction result: {prediction}")
        except Exception as e:
            print(f"Prediction failed: {e}")

if __name__ == "__main__":
    test_model_loading()
