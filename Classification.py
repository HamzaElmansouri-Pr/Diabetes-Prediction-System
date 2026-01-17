import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import xgboost as xgb

def compare_accuracy():
    # Load the data from the excel file into a Pandas dataframe
    df = pd.read_excel('afterinput.xlsx')

    # Split the data into features and target
    X = df[['Gender', 'Age', 'Education', 'Work', 'Cardiac_Arrest_Admission', 'Non_Cardiac_Condition', 'Hypertension'
        , 'Dyslipidemia','Smoking_History', 'Waist', 'Fasting_Blood_Glucose_Value_SI_Units', 'HbA1C_Admission_Value',
            'Lipid_24_Collected', 'Cholesterol_Value_SI_Units', 'Triglycerides_Value_SI_Units', 'BMI',
            'Creatinine_Clearance', 'Heart_Rate','Systolic_BP','Diastolic_BP','Height','Weight','Alcohol_Use']]
    y = df['DM']

    # Diviser les données en ensembles de données d'entraînement et de test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Entraîner un modèle de classification d'arbre de décision
    clf_dt = DecisionTreeClassifier(random_state=42)
    clf_dt.fit(X_train, y_train)
    accuracy_dt = clf_dt.score(X_test, y_test)

    # Train a KNN model
    clf_knn = KNeighborsClassifier(n_neighbors=5)
    clf_knn.fit(X_train, y_train)
    accuracy_knn = clf_knn.score(X_test, y_test)

    # Train a Neural Network model
    model_nn = Sequential()
    model_nn.add(Dense(64, input_dim=X_train.shape[1], activation='relu'))
    model_nn.add(Dense(32, activation='relu'))
    model_nn.add(Dense(1, activation='sigmoid'))
    model_nn.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
    model_nn.fit(X_train, y_train, epochs=50, batch_size=32, verbose=0)
    _, accuracy_nn = model_nn.evaluate(X_test, y_test)

    # Train an XGBoost model
    clf_xgb = xgb.XGBClassifier()
    clf_xgb.fit(X_train, y_train)
    accuracy_xgb = clf_xgb.score(X_test, y_test)

    # Return the dictionary of accuracy scores
    return {'Decision Tree': accuracy_dt,
            'K-Nearest Neighbors(K-NN)': accuracy_knn, 'Artificial Neural Network(ANN)':
                accuracy_nn, 'XGBoost': accuracy_xgb}

accuracy_dict = compare_accuracy()
print(accuracy_dict)

accuracy_table = pd.DataFrame.from_dict(accuracy_dict, orient='index', columns=['Accuracy'])
print(accuracy_table)
