import pandas as pd

from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Load the data from the excel file into a Pandas dataframe
df = pd.read_excel('afterinput.xlsx')

# Split the data into features and target
X = df[['Gender', 'Age', 'Education', 'Work', 'Cardiac_Arrest_Admission', 'Non_Cardiac_Condition', 'Hypertension', 'Dyslipidemia','Smoking_History', 'Waist', 'Fasting_Blood_Glucose_Value_SI_Units', 'HbA1C_Admission_Value', 'Lipid_24_Collected', 'Cholesterol_Value_SI_Units', 'Triglycerides_Value_SI_Units', 'BMI', 'Creatinine_Clearance', 'Heart_Rate','Systolic_BP','Diastolic_BP','Height','Weight','Alcohol_Use']].values
y = df['DM'].values

# Split the data into training and testing datasets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define the model architecture
model = Sequential()
model.add(Dense(64, input_dim=X_train.shape[1], activation='relu'))
model.add(Dense(32, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

# Compile the model
model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])

# Train the model
model.fit(X_train, y_train, epochs=50, batch_size=32, verbose=1)

# Evaluate the model on the test data
_, accuracy = model.evaluate(X_test, y_test)
print('Accuracy: %.2f' % (accuracy*100))
