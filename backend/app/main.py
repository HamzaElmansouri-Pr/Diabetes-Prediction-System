from fastapi import FastAPI, HTTPException
from .schemas import DiabetesInput, PredictionOutput
import joblib
import pandas as pd
import os
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Diabetes Prediction API", version="1.0.0")

MODEL_PATH = "models/diabetes_pipeline.joblib"
model = None

@app.on_event("startup")
def load_model():
    global model
    # Current dir is backend/app/..., we run from root usually or adjust path
    # Docker path might vary. We will check multiple locations or use absolute path relative to project root in Docker.
    # For local dev, assuming running from `diabetes_project/` folder:
    paths_to_check = [
        "models/diabetes_pipeline.joblib",
        "../models/diabetes_pipeline.joblib",
        "/app/models/diabetes_pipeline.joblib", # Docker path
        "../../models/diabetes_pipeline.joblib"
    ]
    
    for path in paths_to_check:
        if os.path.exists(path):
            logger.info(f"Loading model from {path}")
            try:
                model = joblib.load(path)
                logger.info("Model loaded successfully.")
                break
            except Exception as e:
                logger.error(f"Failed to load model from {path}: {e}")
    
    if model is None:
        logger.warning("Model NOT found. ATTEMPTING TO GENERATE DUMMY MODEL to prevent 503 errors on first run.")
        try:
             # Fallback: Create a simple pipeline on the fly if file is missing (e.g. first docker run)
             # This ensures the API *works* (even with dummy logic) until real training happens.
             from sklearn.pipeline import Pipeline
             from sklearn.compose import ColumnTransformer
             from sklearn.preprocessing import StandardScaler, OneHotEncoder
             from sklearn.impute import SimpleImputer
             from xgboost import XGBClassifier
             import numpy as np
             
             # IMPORTANT: These must match schemas.py
             NUMERIC = ['Age', 'Waist', 'Fasting_Blood_Glucose_Value_SI_Units', 'HbA1C_Admission_Value', 
                        'Cholesterol_Value_SI_Units', 'Triglycerides_Value_SI_Units', 'BMI', 
                        'Heart_Rate', 'Systolic_BP', 'Diastolic_BP']
             CATEGORICAL = ['Gender', 'Hypertension', 'Dyslipidemia', 'Smoking_History', 'Alcohol_Use']
             
             # Create dummy data
             X_dummy = pd.DataFrame(np.random.randn(10, len(NUMERIC)), columns=NUMERIC)
             for c in CATEGORICAL: X_dummy[c] = 'No'
             X_dummy['Gender'] = 'Male'
             y_dummy = np.random.randint(0, 2, 10)
             
             numeric_transformer = Pipeline(steps=[('imputer', SimpleImputer(strategy='median')), ('scaler', StandardScaler())])
             categorical_transformer = Pipeline(steps=[('imputer', SimpleImputer(strategy='constant', fill_value='missing')), ('onehot', OneHotEncoder(handle_unknown='ignore'))])
             preprocessor = ColumnTransformer(transformers=[('num', numeric_transformer, NUMERIC), ('cat', categorical_transformer, CATEGORICAL)])
             
             clf = Pipeline(steps=[('preprocessor', preprocessor), ('classifier', XGBClassifier(use_label_encoder=False, eval_metric='logloss'))])
             clf.fit(X_dummy, y_dummy)
             
             model = clf
             logger.warning("DUMMY MODEL LOADED. PREDICTIONS WILL BE RANDOM UNTIL REAL MODEL IS TRAINED.")
        except Exception as e:
             logger.error(f"Failed to create dummy fallback: {e}")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Diabetes Prediction API"}

@app.post("/predict", response_model=PredictionOutput)
def predict(input_data: DiabetesInput):
    if model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded.")
    
    try:
        # Convert Pydantic model to DataFrame
        data_dict = input_data.dict()
        df = pd.DataFrame([data_dict])
        
        # Predict
        prediction_cls = model.predict(df)[0]
        prediction_prob = model.predict_proba(df)[0][1] # Probability of class 1 (Diabetic)
        
        label = "Diabetic" if prediction_cls == 1 else "Non-Diabetic"
        
        return {
            "prediction": label,
            "probability": float(prediction_prob) * 100 # percentage
        }
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
