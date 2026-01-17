


import pandas as pd
def find_qualitative_columns(filename):
    # Chargez le fichier Excel dans une base de données pandas
    df = pd.read_excel(filename)

    # Parcourez chaque colonne de la base de données et vérifiez si elle contient des variables qualitatives
    qualitative_columns = []
    for col in df.columns:
        # Vérifier si la colonne contient des types de données non numériques
        if df[col].dtype == 'O' or pd.api.types.is_categorical_dtype(df[col]):
            qualitative_columns.append(col)

    # Print la liste des colonnes qui contiennent des variables qualitatives (juste pour s'assurer qu'il n'y a pas d'erreurs)
    print('Columns with qualitative variables:', qualitative_columns)
    # return ces Colonnes dans une table
    return qualitative_columns

#find_qualitative_columns("newdata.xlsx")

def convert_QL_to_QN(file, columns_QL):
    # Chargez le fichier Excel dans une base de données pandas
    df = pd.read_excel(file)

    # Sélectionnez la colonne à convertir (remplacez 'column_name' par le nom réel de la colonne)
    for col_name in columns_QL:

        # Récupère les catégories de la colonne sélectionnée
        categories = df[col_name].astype('category').cat.categories

        # Print le mapping entre les anciennes et les nouvelles valeurs de la colonne sélectionnée
        print(f"Column {col_name} mapping:")
        for code, category in enumerate(categories):
            print(f"{category} -> {code}")

        # Convertir la colonne sélectionnée en une variable quantitative avec des codes numériques
        df[col_name] = pd.Categorical(df[col_name], categories=categories).codes

    # Enregistrez le dataframe modifié dans un nouveau fichier Excel
    with pd.ExcelWriter(file) as writer:
        df.to_excel(writer, index=False)
tab_QL = find_qualitative_columns("newdata.xlsx")
convert_QL_to_QN("newdata.xlsx", tab_QL)
