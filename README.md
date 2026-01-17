# 🏥 AI-Powered Diabetes Prediction System

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68%2B-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0%2B-red)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED)
![Model](https://img.shields.io/badge/Model-XGBoost-orange)

A professional, production-ready machine learning application designed to predict the likelihood of diabetes in patients based on medical diagnostics. This project refactors a legacy script-based approach into a scalable, containerized Full-Stack AI solution.

---

## 🚀 Features

*   **Machine Learning Pipeline**: Automated data cleaning, imputation, scaling, and training using `Scikit-learn` and `XGBoost`.
*   **Production API**: High-performance REST API built with **FastAPI** serving the trained model.
*   **Interactive UI**: User-friendly web interface built with **Streamlit** for real-time predictions.
*   **Robust Architecture**: 
    *   Validation with `Pydantic`.
    *   Modular logic (Training vs Inference).
    *   Logging and Error Handling.
*   **DevOps Ready**: Fully containerized with `Docker` and orchestrated via `Docker Compose`.

---

## 📂 Project Structure

```bash
diabetes_project/
├── backend/            # FastAPI Application
│   ├── app/
│   │   ├── main.py     # API Endpoints
│   │   └── schemas.py  # Pydantic Models
│   └── Dockerfile
├── frontend/           # Streamlit Web UI
│   ├── app.py
│   └── Dockerfile
├── models/             # Serialized ML Models (.joblib)
├── training/           # ML Training Pipeline
│   ├── data/           # Dataset storage
│   └── train.py        # Pipeline script (ETL + Train + Save)
├── docker-compose.yml  # Container Orchestration
└── requirements.txt    # Project Dependencies
```

---

## 🛠️ Quick Start

### Option 1: Using Docker (Recommended)

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/diabetes-prediction-system.git
    cd diabetes-prediction-system
    ```

2.  **Start the application**:
    ```bash
    docker-compose up --build
    ```

3.  **Access the services**:
    *   **Frontend UI**: [http://localhost:8501](http://localhost:8501)
    *   **Backend API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 2: Manual Installation

1.  **Install dependencies**:
    ```bash
    pip install -r diabetes_project/requirements.txt
    ```

2.  **Train the model**:
    ```bash
    python diabetes_project/training/train.py
    ```

3.  **Run the Backend**:
    ```bash
    cd diabetes_project/backend
    uvicorn app.main:app --reload
    ```

4.  **Run the Frontend**:
    ```bash
    cd diabetes_project/frontend
    streamlit run app.py
    ```

---

## 🧠 Model & Data

The system uses a pipeline that handles missing values (Median/Constant imputation) and encodes categorical variables before feeding them into an **XGBoost Classifier**.

**Key Inputs:**
*   **Demographics**: Age, Gender
*   **Vitals**: BMI, Waist Circumference, Blood Pressure (Systolic/Diastolic)
*   **Lab Results**: Fasting Glucose, HbA1C, Cholesterol, Triglycerides
*   **History**: Smoking, Alcohol Use, Hypertension, Dyslipidemia

---

## 🛡️ License

This project is open-source and available under the [MIT License](LICENSE).
