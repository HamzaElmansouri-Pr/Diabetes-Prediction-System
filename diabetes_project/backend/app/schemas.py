from pydantic import BaseModel, Field
from typing import Optional

class DiabetesInput(BaseModel):
    # Numeric Features
    Age: float = Field(..., example=50, description="Age of the patient")
    Waist: float = Field(..., example=90, description="Waist circumference in cm")
    Fasting_Blood_Glucose_Value_SI_Units: float = Field(..., example=5.5, description="Fasting Blood Glucose (mmol/L)")
    HbA1C_Admission_Value: float = Field(..., example=5.7, description="HbA1C percentage")
    Cholesterol_Value_SI_Units: float = Field(..., example=4.5, description="Cholesterol (mmol/L)")
    Triglycerides_Value_SI_Units: float = Field(..., example=1.7, description="Triglycerides (mmol/L)")
    BMI: float = Field(..., example=25.0, description="Body Mass Index")
    Heart_Rate: float = Field(..., example=70, description="Heart Rate (bpm)")
    Systolic_BP: float = Field(..., example=120, description="Systolic Blood Pressure")
    Diastolic_BP: float = Field(..., example=80, description="Diastolic Blood Pressure")

    # Categorical Features
    Gender: str = Field(..., example="Male", description="Gender")
    Hypertension: str = Field(..., example="No", description="Hypertension?")
    Dyslipidemia: str = Field(..., example="No", description="Dyslipidemia?")
    Smoking_History: str = Field(..., example="No", description="Smoking History")
    Alcohol_Use: str = Field(..., example="No", description="Alcohol Use")

class PredictionOutput(BaseModel):
    prediction: str = Field(..., example="Diabetic")
    probability: float = Field(..., example=0.85)
