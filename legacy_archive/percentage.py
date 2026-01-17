import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
# Load the dataset
df = pd.read_excel('afterinput.xlsx')

# Create a scatter plot
plt.scatter(df['Education'], df['Hypertension'])

# Set the title and axis labels
plt.title("Relation between Education and Hypertension")
plt.xlabel("Education")
plt.ylabel("Hypertension")

# Show the plot
plt.show()