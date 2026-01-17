
import pandas as pd



# find_qualitative_columns("newdata.xlsx")



#trouver les columns qui est qualitative et les retourner dans un tableau
def find_qualitative_columns(filename):
    # Load the Excel file into a pandas dataframe
    df = pd.read_excel(filename)
    # Loop through each column in the dataframe and check if it contains qualitative variables
    qualitative_columns = []
    for col in df.columns:
        # Check if the column contains non-numeric data types (i.e. object or categorical)
        if df[col].dtype == 'O' or pd.api.types.is_categorical_dtype(df[col]):
            qualitative_columns.append(col)

    # Print the list of columns that contain qualitative variables
    print('Columns with qualitative variables:', qualitative_columns)
    return qualitative_columns
#find_qualitative_columns("newdata.xlsx")
#Fonction converter la retour de fonction passé au Qantitative et affiché chaque valeur est sont code


def convert_QL_to_QN(file, columns_QL):
    # Load the Excel file into a pandas dataframe
    df = pd.read_excel(file)

    # Select the column to be converted (replace 'column_name' with the actual column name)
    for col_name in columns_QL:

        # Get the categories of the selected column
        categories = df[col_name].astype('category').cat.categories

        # Print the mapping between the old and new values of the selected column
        print(f"Column {col_name} mapping:")
        for code, category in enumerate(categories):
            print(f"{category} -> {code}")

        # Convert the selected column to a quantitative variable with numerical codes
        df[col_name] = pd.Categorical(df[col_name], categories=categories).codes

    # Save the modified dataframe to a new Excel file
    with pd.ExcelWriter(file) as writer:
        df.to_excel(writer, index=False)

#find_qualitative_columns return table has qualitative columns
tab_QL = find_qualitative_columns("newdata.xlsx")
convert_QL_to_QN("newdata.xlsx", tab_QL)



#Fonction supprimer les columns qui passer 25% de cellule vide
def delete_columns_with_empty_cells(filename, columns):
    df = pd.read_excel(filename)
    for column_name in columns:
        column = df[column_name]
        # Calcul le nombre des cellules vide sur le colonne
        num_empty_cells = column.isnull().sum()
        # Calculer le pourcentage des cellules vides sur les colonnes
        percent_empty_cells = num_empty_cells / len(column) * 100
        # supression des colonnes qui sont plus grande de 25%
        if percent_empty_cells > 25:
            df.drop(column_name, axis=1, inplace=True)
            print(f'{column_name} has been deleted because it had {percent_empty_cells:.2f}% empty cells')
    # Enregistrement
    df.to_excel(filename, index=False)
tab = ['Gender', 'Age', 'Education', 'Work', 'Cardiac_Arrest_Admission',
       'Non_Cardiac_Condition', 'Hypertension',
       'Dyslipidemia','Smoking_History', 'Waist','Lipid_24_Collected',
       'Cholesterol_Value_SI_Units', 'Triglycerides_Value_SI_Units', 'BMI', 'Creatinine_Clearance',
       'Heart_Rate','Systolic_BP','Diastolic_BP','Height','Weight','Alcohol_Use']
delete_columns_with_empty_cells("newdata.xlsx",tab)

#Clean les unité des columns
def clean_Unité(df, column: str, min: float, max: float, conv: float = 1.0) -> None:
    wrong_values = []
    for i in range(len(df[column])):
        if df[column][i] != df[column][i]:
            continue
        value = float(df[column][i])
        if min <= value and value <= max:
            continue
        elif min <= (value*conv) and (value*conv) <= max:
            df.loc[i, column] = value*conv
        #elif df.loc[i, column] == 0:
            #df.loc[i, column] = ""
        else:
            wrong_values.append(
                {"id": i, "value": df[column][i], "min": min, "max": max, "minConv": min/conv, "maxConv": max/conv})
        # Save the modified dataframe to a new Excel file
    with pd.ExcelWriter("afterClean.xlsx") as writer:
        df.to_excel(writer, index=False)
    # write the wrong values to a file for later inspection
    with open("variablesToClean3.txt", "a") as f:
        f.write(str(column)+" " + str(len(wrong_values))+"\n")
        for i in wrong_values:
            f.write(str(i)+"\n")

# read the Excel file into a dataframe
df = pd.read_excel("afterClean_1.xlsx")

clean_Unité(df,"Cholesterol_Value_SI_Units",min=0.0, max=147.2, conv=0.02586)
"""-------Cholesterol SI unité est mmol/l--------:
To get from mg/dL to SI (in mmol/L) multiply by 0.02586."""

clean_Unité(df,column="Triglycerides_Value_SI_Units",min=0.01 ,max=22.58,conv=0.01129)
clean_Unité(df,column="Fasting_Blood_Glucose_Value_SI_Units",min=0.2 ,max=20,conv=0.02586)


clean_Unité(file="newdata.xlsx",column="Weight",min=30,max=280,conv=0.454)

"""------Weight-----
SI unité est Kg Pour converter Lbs or Pound to kg multipl au 0.454   
"""

clean_Unité(df, column="Year_DM_Diagnosed", min=1967 ,max=2014,conv=1)
"""
-----Year_Diagnosed------
Dans le Big-Data(Gulf.xlsx) calculons les ages par l'années 2013 ainsi les dates des arrives
"""
clean_Unité(df, column="DM_Duration", min=0 ,max=46,conv=1)
"""-----DM-Duratio-------
le min d'année de diagnose est 1967 et le max est 2013 alors le max de duration doit 46
"""

clean_Unité(df, column="Heart_Rate", min=24 ,max=223,conv=1)
"""
----Heart Rate-----
Pour un adulte le maximum de mise en minutes est de 212 et le min est de 40 par minute mais dans quelque cas peut étre moin de 30"""


clean_Unité(df, column="HbA1C_Admission_Value", min=1 ,max=21,conv=1)
"""
------HbA1C Admission------ 
utilisé les persentage%
"""
clean_Unité(df, column="BMI", min=0 ,max=97,conv=1)

clean_Unité(df, column="Creatinine_Clearance", min=0 ,max=1170,conv=59.89)
"""
---- Creatinine_Clearance----
 mL/min or  mL/s 
 we will converte from ML/s to ml/min we need to multiply in 59.89

"""
# save the cleaned data to a new Excel file
df.to_excel("afterClean_2.xlsx", index=False)

