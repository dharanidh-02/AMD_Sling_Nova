from ultralytics import YOLO
import xgboost as xgb
import joblib
import pandas as pd
import numpy as np
import os

class MLInference:
    def __init__(self, classifier_path, regressor_path, yolo_path):
        self.classifier = None
        self.regressor = None
        self.yolo_model = None
        
        try:
            if os.path.exists(classifier_path):
                self.classifier = joblib.load(classifier_path)
            if os.path.exists(regressor_path):
                self.regressor = joblib.load(regressor_path)
            if os.path.exists(yolo_path):
                # YOLO can be a directory (saved_model) or a .pt file
                self.yolo_model = YOLO(yolo_path)
        except Exception as e:
            print(f"Error loading models: {e}")

    def predict_health(self, telemetry_data: dict):
        """
        Predicts failure risk (Classification) and RUL (Regression).
        """
        # Convert dict to DataFrame for XGBoost
        df = pd.DataFrame([telemetry_data])
        
        results = {
            "risk": 0.0,
            "rul": 0.0,
            "class": "Unknown",
            "confidence": 0.0
        }

        if self.classifier:
            # XGBoost Classifier
            # result = self.classifier.predict_proba(df)[0]
            # risk = result[1] # Assuming 1 is failure
            # For now, if it's a simple classifier:
            pred = self.classifier.predict(df)[0]
            results["risk"] = float(pred) # Simplified
            results["class"] = "Likely Failure" if pred > 0.5 else "Nominal"
            
        if self.regressor:
            # XGBoost Regressor for RUL
            rul_pred = self.regressor.predict(df)[0]
            results["rul"] = float(rul_pred)

        results["confidence"] = 0.95 # Mock confidence or extract from model if possible
        return results

    def detect_components(self, image_path):
        """
        Detects electronic components using YOLO.
        """
        if not self.yolo_model:
            return []

        results = self.yolo_model(image_path)
        detections = []
        for result in results:
            for box in result.boxes:
                detections.append({
                    "type": result.names[int(box.cls)],
                    "confidence": float(box.conf),
                    "box": box.xyxy[0].tolist()
                })
        return detections
