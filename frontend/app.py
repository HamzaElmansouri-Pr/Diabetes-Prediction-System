import streamlit as st
import requests
import json

st.set_page_config(page_title="Diabetes Prediction System", layout="wide")

API_URL = "http://backend:8000/predict" # For Docker
# API_URL = "http://localhost:8000/predict" # For local testing override

st.title("🏥 Diabetes Prediction System (AI-Powered)")
st.markdown("Enter patient medical records below to get a real-time prediction.")

with st.sidebar:
    st.header("Configuration")
    if st.checkbox("Override API URL"):
        API_URL = st.text_input("API URL", value="http://localhost:8000/predict")

# Form
with st.form("prediction_form"):
    st.subheader("Patient Demographics")
    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input("Age", min_value=0, max_value=120, value=50)
        gender = st.selectbox("Gender", ["Male", "Female"])
    with c2:
        height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=170.0)
        weight = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0, value=70.0)
    with c3:
        waist = st.number_input("Waist (cm)", min_value=30.0, max_value=200.0, value=90.0)
        
        # Calculate BMI automatically helper
        calculated_bmi = weight / ((height/100)**2)
        bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=float(f"{calculated_bmi:.2f}"), help="Calculated from Height/Weight")

    st.subheader("Medical History")
    m1, m2, m3 = st.columns(3)
    with m1:
        smoking = st.selectbox("Smoking History", ["Never", "current", "former", "No Info"])
        alcohol = st.selectbox("Alcohol Use", ["Yes", "No"]) 
    with m2:
        hypertension = st.selectbox("Hypertension", ["Yes", "No"])
    with m3:
        dyslipidemia = st.selectbox("Dyslipidemia", ["Yes", "No"])
    
    st.subheader("Lab Results (SI Units)")
    l1, l2, l3 = st.columns(3)
    with l1:
        glucose = st.number_input("Fasting Glucose (mmol/L)", 0.0, 50.0, 5.5)
        hba1c = st.number_input("HbA1C (%)", 0.0, 20.0, 5.7)
    with l2:
        cholesterol = st.number_input("Cholesterol (mmol/L)", 0.0, 20.0, 4.5)
        triglycerides = st.number_input("Triglycerides (mmol/L)", 0.0, 20.0, 1.7)
    with l3:
        heart_rate = st.number_input("Heart Rate", 30.0, 250.0, 70.0)
        sys_bp = st.number_input("Systolic BP", 50.0, 250.0, 120.0)
        dia_bp = st.number_input("Diastolic BP", 30.0, 150.0, 80.0)

    submit_button = st.form_submit_button("Predict Diabetes Risk")

if submit_button:
    # Construct Payload
    payload = {
        "Age": age,
        "Waist": waist,
        "Fasting_Blood_Glucose_Value_SI_Units": glucose,
        "HbA1C_Admission_Value": hba1c,
        "Cholesterol_Value_SI_Units": cholesterol,
        "Triglycerides_Value_SI_Units": triglycerides,
        "BMI": bmi,
        "Heart_Rate": heart_rate,
        "Systolic_BP": sys_bp,
        "Diastolic_BP": dia_bp,
        "Gender": gender,
        # Education, Work, Cardiac, Non-Cardiac, Height, Weight REMOVED
        "Hypertension": hypertension,
        "Dyslipidemia": dyslipidemia,
        "Smoking_History": smoking,
        "Alcohol_Use": alcohol
    }
    
    try:
        with st.spinner("Analyzing parameters..."):
            response = requests.post(API_URL, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            pred = result["prediction"]
            prob = result["probability"]
            
            if pred == "Diabetic":
                st.error(f"### Prediction: {pred}")
                st.warning(f"Probability: {prob:.2f}%")
            else:
                st.success(f"### Prediction: {pred}")
                st.info(f"Probability: {prob:.2f}%")
        else:
            st.error(f"Error {response.status_code}: {response.text}")
            
    except Exception as e:
        st.error(f"Connection Error: {e}")
        st.write("Ensure the backend API is running.")
