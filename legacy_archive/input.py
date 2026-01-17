import pandas as pd



from fancyimpute import IterativeImputer
#complete valeur avec méthode Multiple Imputation
def impute_missing_values_Multiple_Imputation(input_path,tabMu,tabMe):
    # Lire le fichier de base de donnée
    df = pd.read_excel(input_path)

    # sélectionner uniquement les colonnes pour imputer les valeurs manquantes
    df_to_impute = df[tabMu]
    df_to_impute1 = df[tabMe]
    # créer une instance de la classe IterativeImputer
    imputer = IterativeImputer()

    # impute missing values using Multiple Imputation
    df_imputed = pd.DataFrame(imputer.fit_transform(df_to_impute))
    # impute missing values using the median
    df_imputed1 = df_to_impute1.fillna(df_to_impute1.median())


    # copier les valeurs imputées dans le dataframe d'origine
    df[tabMu] = df_imputed
    # copier les valeurs imputées dans le dataframe d'origine
    df[tabMe] = df_imputed1
    # réécrire l'ensemble de données mis à jour dans le même fichier Excel, en écrasant la feuille existante
    with pd.ExcelWriter("afterinput.xlsx", engine='openpyxl', mode='w') as writer:
        df.to_excel(writer, index=False)


table = ['Fasting_Blood_Glucose_Value_SI_Units', 'HbA1C_Admission_Value','Cholesterol_Value_SI_Units',
         'Triglycerides_Value_SI_Units', 'BMI', 'Creatinine_Clearance',
         'Heart_Rate','Systolic_BP','Diastolic_BP','Alcohol_Use']

table1=['Waist','Height','Weight']
impute_missing_values_Multiple_Imputation("afterClean_2.xlsx",table,table1)

