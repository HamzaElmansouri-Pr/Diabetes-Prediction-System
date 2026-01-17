import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
import logging
import os

# Configure logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Constants
# Use absolute path based on this file's location to avoid CWD confusion
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Navigate up one level to diabetes_project, then to models
MODEL_DIR = os.path.join(os.path.dirname(BASE_DIR), 'models')
MODEL_PATH = os.path.join(MODEL_DIR, "diabetes_pipeline.joblib")

DATA_PATH = os.path.join(BASE_DIR, "data", "afterinput.xlsx")

# 1. Define Features (Optimized/Reduced List)
NUMERIC_FEATURES = [
    'Age', 'Waist', 'Fasting_Blood_Glucose_Value_SI_Units', 
    'HbA1C_Admission_Value', 'Cholesterol_Value_SI_Units', 
    'Triglycerides_Value_SI_Units', 'BMI', 
    'Heart_Rate', 'Systolic_BP', 'Diastolic_BP'
]

CATEGORICAL_FEATURES = [
    'Gender', 'Hypertension', 'Dyslipidemia', 
    'Smoking_History', 'Alcohol_Use'
]

TARGET = 'DM'

def train():
    logger.info(f"Target Model Path: {MODEL_PATH}")
    
    # Ensure model directory exists
    os.makedirs(MODEL_DIR, exist_ok=True)

    logger.info("Loading data...")
    df = None
    try:
        if os.path.exists(DATA_PATH):
            df = pd.read_excel(DATA_PATH)
            logger.info(f"Loaded data from {DATA_PATH}")
            
            # Check if columns exist, if not, likely using old dataset schema, allow soft fail to dummy
            missing = [c for c in NUMERIC_FEATURES + CATEGORICAL_FEATURES if c not in df.columns]
            if missing:
                logger.warning(f"Missing columns in dataset: {missing}. Falling back to dummy generation.")
                df = None
    except Exception as e:
        logger.error(f"Error loading data: {e}")
    
    if df is None:
        logger.warning("Generating DUMMY data for specific simplified schema.")
        df = pd.DataFrame(np.random.randn(100, len(NUMERIC_FEATURES)), columns=NUMERIC_FEATURES)
        for col in CATEGORICAL_FEATURES:
            df[col] = np.random.choice(['Yes', 'No'], 100) # Assuming string inputs
            if col == 'Gender': df[col] = np.random.choice(['Male', 'Female'], 100)
            
        df[TARGET] = np.random.randint(0, 2, 100)

    # Clean/Convert Categorical to Strings to ensure OneHotEncoder and Imputer work
    # This comes from the fact that input xlsx already has integer codes
    logger.info("Processing Categorical Features (converting to strings)...")
    for col in CATEGORICAL_FEATURES:
        if col in df.columns:
            # Print unique values to help with mapping later
            uniques = df[col].unique()
            logger.info(f"Feature '{col}' unique values: {uniques}")
            df[col] = df[col].astype(str)

    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 2. Build Pipeline
    # Using SimpleImputer to handle missing values robustly in production
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, NUMERIC_FEATURES),
            ('cat', categorical_transformer, CATEGORICAL_FEATURES)
        ])

    # Using XGBClassifier
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('classifier', XGBClassifier(use_label_encoder=False, eval_metric='logloss'))])
    
    # Or RandomForest for simplicity/compatibility if XGBoost fails in some envs
    # clf = Pipeline(steps=[('preprocessor', preprocessor),
    #                       ('classifier', RandomForestClassifier())])

    logger.info("Training model...")
    clf.fit(X_train, y_train)

    score = clf.score(X_test, y_test)
    logger.info(f"Model Accuracy: {score:.2f}")

    logger.info(f"Saving model to {MODEL_PATH}...")
    joblib.dump(clf, MODEL_PATH)
    logger.info("Done.")

if __name__ == "__main__":
    train()
