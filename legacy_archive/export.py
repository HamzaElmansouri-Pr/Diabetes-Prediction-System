import pandas as pd
from ydata_profiling import ProfileReport
# Load your data into a pandas DataFrame
data = pd.read_excel("afterinput.xlsx")

# Generate a profile report
profile = ProfileReport(data)

# Save the report to an HTML file
profile.to_file("report.html")

















"""
import pandas as pd
# Lire le fichier Excel dans un pandas DataFrame
deb = pd.read_excel('BD.xlsx')

# Sélectionnez un sous-ensemble de colonnes par nom
table = ['Gender', 'Age', 'Education', 'Work', 'Cardiac_Arrest_Admission',
         'Non_Cardiac_Condition', 'Hypertension', 'Dyslipidemia', 'DM',
         'Year_DM_Diagnosed', 'DM_Duration', 'DM_Type',
         'DM_Treatment', 'Smoking_History', 'Waist',
         'Fasting_Blood_Glucose_Value_SI_Units', 'HbA1C_Admission_Value', 'Lipid_24_Collected',
         'Cholesterol_Value_SI_Units', 'Triglycerides_Value_SI_Units', 'BMI',
         'Creatinine_Clearance', 'Heart_Rate','Systolic_BP','Diastolic_BP',
         'Height','Weight','Alcohol_Use']
deb = deb[table]

# Enregistrez le DataFrame résultant dans un nouveau fichier Excel
deb.to_excel('newdata.xlsx', index=False)
"""