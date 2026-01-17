import pandas as pd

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
        elif df.loc[i, column] == 0:
            df.loc[i, column] = ""
        else:
            wrong_values.append(
                {"id": i, "value": df[column][i], "min": min, "max": max, "minConv": min/conv, "maxConv": max/conv})
        # Save the modified dataframe to a new Excel file
    with pd.ExcelWriter("afterClean.xlsx") as writer:
        df.to_excel(writer, index=False)
    # write the wrong values to a file for later inspection
    with open("variablesToClean3.txt", "a") as f:
        f.write("_________________________________________________________________________________________________________________________________________________________________\n")
        f.write(str(column)+" " + str(len(wrong_values))+"\n")
        f.write("_________________________________________________________________________________________________________________________________________________________________\n")
        for i in wrong_values:
            f.write(str(i)+"\n")

# read the Excel file into a dataframe
df = pd.read_excel("afterClean_1.xlsx")

clean_Unité(df,"Cholesterol_Value_SI_Units",min=0.0, max=147.2, conv=0.02586)
"""-------Cholesterol SI unité est mmol/l--------:
To get from mg/dL to SI (in mmol/L) multiply by 0.02586."""

clean_Unité(df,column="Triglycerides_Value_SI_Units",min=0.01 ,max=22.58,conv=0.01129)
clean_Unité(df,column="Fasting_Blood_Glucose_Value_SI_Units",min=0.2 ,max=20,conv=0.056)
#clean_Unité(file="newdata.xlsx",column="Weight",min=30,max=280,conv=0.454)
clean_Unité(df,column="Weight",min=30,max=280,conv=0.1)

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
for adult the max of bet in minutes is 212 and the min is 40 per minutes mais dans quelque cas peut étre moin de 30 
"""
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