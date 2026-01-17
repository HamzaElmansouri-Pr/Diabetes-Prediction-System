import pandas as pd
from pandas_profiling import ProfileReport
# Load your data into a pandas DataFrame
data = pd.read_csv("your_data.csv")

# Generate a profile report
profile = ProfileReport(data)

# Save the report to an HTML file
profile.to_file("report.html")
