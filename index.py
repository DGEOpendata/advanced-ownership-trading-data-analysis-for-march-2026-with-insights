python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
data_path = "Ownership_Trading_Summary_MAR.xlsx" # Replace with actual dataset path
data = pd.read_excel(data_path)

# Data Cleaning and Preprocessing
data = data.dropna()  # Remove rows with missing values
data['Net Value'] = data['Buy Value'] - data['Sell Value'] # Calculate Net Value

# Filter data by category (e.g., Foreign investors)
foreign_data = data[data['Category'] == 'Foreign']

# Example Visualization: Foreign Investors' Trading Volume
plt.figure(figsize=(10, 6))
sns.barplot(x='Date', y='Total Volume', data=foreign_data)
plt.title('Foreign Investors - Total Trading Volume in March 2026')
plt.xticks(rotation=45)
plt.ylabel('Total Volume')
plt.xlabel('Date')
plt.tight_layout()
plt.show()

# Save processed data to a new file
processed_data_path = "Processed_Trading_Summary_MAR.xlsx"
data.to_excel(processed_data_path, index=False)
print(f"Processed data saved to {processed_data_path}")
