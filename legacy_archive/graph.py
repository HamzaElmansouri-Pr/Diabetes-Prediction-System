import pandas as pd
import matplotlib.pyplot as plt

# Read data from Excel file
final_data = pd.read_excel("afterinput.xlsx")

# Create stacked bar chart
plt.bar(final_data['DM'], final_data['Current_Smoker'], color="blue")
plt.bar(final_data['DM'], final_data['Former_Smoker'], color="green", bottom=final_data['Current_Smoker'])

# Add labels and title
plt.xlabel("DM")
plt.ylabel("Smoking Status")
plt.title("Smoking Status by DM")

# Add legend
plt.legend(["Current Smoker", "Former Smoker"])

# Show plot
plt.show()


















"""
# Read data from Excel file
final_data = pd.read_excel("afterinput.xlsx")

# Create scatter plot
plt.scatter(final_data['DM'], final_data['Smoking_History'], color="red", marker="+")


#plt.ylabel('Cholesterol')
#plt.scatter(final_data['DM'],final_data['Cholesterol_Value_SI_Units'],color="green",marker="+")
#plt.scatter(final_data['DM'],final_data['Triglycerides_Value_SI_Units'],color="blue",marker="+")

# Set labels for x and y axes
plt.xlabel('DM')
plt.ylabel('cholesterol')

# Set title for the plot
plt.title('colest vs DM')

# Show the plot
plt.show()
#Ce code lit les données à partir du fichier Excel "afterinput.xlsx" en utilisant la bibliothèque pandas, crée un nuage de points en utilisant la bibliothèque matplotlib, et définit les étiquettes des axes x et y, ainsi que le titre du graphique. Les étiquettes des axes ont été modifiées pour refléter les variables correctes.
"""