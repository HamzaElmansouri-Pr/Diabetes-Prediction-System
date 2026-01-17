import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

# Load the data from the excel file into a Pandas dataframe
df = pd.read_excel('afterinput.xlsx')

# Split the data into features and target
X = df[['Gender', 'Age', 'Education', 'Work', 'Cardiac_Arrest_Admission', 'Non_Cardiac_Condition', 'Hypertension', 'Dyslipidemia','Smoking_History', 'Waist', 'Fasting_Blood_Glucose_Value_SI_Units', 'HbA1C_Admission_Value', 'Lipid_24_Collected', 'Cholesterol_Value_SI_Units', 'Triglycerides_Value_SI_Units', 'BMI', 'Creatinine_Clearance', 'Heart_Rate','Systolic_BP','Diastolic_BP','Height','Weight','Alcohol_Use']]
y = df['DM']

# Split the data into training and testing datasets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Decision Tree Classifier model
clf = DecisionTreeClassifier(random_state=42)
clf.fit(X_train, y_train)

# Predict the target variable on the test data
y_pred = clf.predict(X_test)

# Print the accuracy score of the model on the test data
accuracy = clf.score(X_test, y_test)
print('Accuracy: %.2f' % (accuracy*100))
