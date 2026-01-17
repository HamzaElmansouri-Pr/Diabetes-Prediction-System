import pandas as pd
import matplotlib.pyplot as plt
# Load data from Excel file
df = pd.read_excel('afterinput.xlsx')
# Create a dictionary to map education codes to their meanings
edu_map = {
    0: 'Below secondary school (high school)',
    1: 'Graduated from college',
    2: 'No school',
    3: 'Post-graduate degree',
    4: 'Secondary school (high school)',
    5: 'Some college or vocational school'
}
# le mapping de column education
df['Education'] = df['Education'].map(edu_map)
#crée une table de pivotement de style feuille de calcul sous forme de DataFrame.
pivot_table = pd.pivot_table(df, values='DM', index='Education', aggfunc=['count', 'mean'])
# Creation de graph (type:pie)
pie_chart = pivot_table.plot.pie(y=('count', 'DM'), figsize=(5, 5))
# Ajouter le titre de Graph
plt.title('Relation entre Diabette(DM) et l'+'Education')
# afficher le graph
plt.show()







"""
# Group data by gender and calculate the count and percentage of DM for each group
dm_by_gender = df.groupby("Gender")["DM"].value_counts(normalize=True) * 100
dm_by_gender = dm_by_gender.rename("Percentage").reset_index()

table = pd.pivot_table(dm_by_gender, index="Gender", columns="DM", values="Percentage")
table.columns = ["No DM", "DM"]
table.index = ["Female", "Male"]
table.index.name = "Gender"
print(tabulate(table, headers='keys', tablefmt='psql', numalign="center", stralign="center"))
"""

















"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate
# Load data from Excel file
df = pd.read_excel("afterinput.xlsx")

# Group data by gender and calculate the mean of DM for each group
dm_by_gender = df.groupby("Gender")["DM"].mean()

# Define colors for the bar plot
colors = ["indianred","steelblue"]

# Create a bar plot to visualize the results
sns.barplot(x=dm_by_gender.index, y=dm_by_gender.values, palette=colors)
plt.title("Prevalence of DM by Gender")
plt.xlabel("Gender")
plt.ylabel("Prevalence of DM")
#plt.show()

# Group data by gender and calculate the count and percentage of DM for each group
dm_by_gender = df.groupby("Gender")["DM"].value_counts(normalize=True) * 100
dm_by_gender = dm_by_gender.rename("Percentage").reset_index()

table = pd.pivot_table(dm_by_gender, index="Gender", columns="DM", values="Percentage")
table.columns = ["No DM", "DM"]
table.index = ["Female", "Male"]
table.index.name = "Gender"
print(tabulate(table, headers='keys', tablefmt='psql', numalign="center", stralign="center"))





import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data from Excel file
df = pd.read_excel("afterinput.xlsx")

# Group data by gender and calculate the mean of DM for each group
dm_by_gender = df.groupby("Gender")["DM"].mean()

# Define colors for the bar plot
colors = ["steelblue", "indianred"]

# Create a bar plot to visualize the results
sns.barplot(x=dm_by_gender.index, y=dm_by_gender.values, palette=colors)
plt.title("Prevalence of DM by Gender")
plt.xlabel("Gender")
plt.ylabel("Prevalence of DM")
plt.show()
"""
