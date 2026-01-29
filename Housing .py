# SCENARIO 3: Housing Dataset Analysis (No seaborn)
print("Swetha 24BAD123")
# 1. Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# 2. Load the dataset
file_path = r"C:\Users\Swetha Palanivelu\OneDrive - Kumaraguru College of Technology\Desktop\PY\Housing.csv"
df = pd.read_csv(file_path)

# 3. Inspect columns and structure
print("COLUMNS:\n", df.columns)
print("\nHEAD:\n", df.head())
print("\nINFO:")
df.info()

# 4. Detect missing values
print("\nMISSING VALUES:\n", df.isnull().sum())

# 5. Describe numerical features
print("\nDESCRIBE:\n", df.describe())

# 6. Scatter plot – Area vs Price
plt.figure()
plt.scatter(df["area"], df["price"])
plt.xlabel("Area")
plt.ylabel("Price")
plt.title("Area vs Price")
plt.show()

# 7. Scatter plot – Bedrooms vs Price
plt.figure()
plt.scatter(df["bedrooms"], df["price"])
plt.xlabel("Bedrooms")
plt.ylabel("Price")
plt.title("Bedrooms vs Price")
plt.show()

# 8. Correlation matrix
corr_matrix = df.corr(numeric_only=True)
print("\nCORRELATION MATRIX:\n", corr_matrix)

# 9. Heatmap using matplotlib only
plt.figure()
plt.imshow(corr_matrix)
plt.colorbar()
plt.xticks(range(len(corr_matrix.columns)), corr_matrix.columns, rotation=90)
plt.yticks(range(len(corr_matrix.columns)), corr_matrix.columns)
plt.title("Correlation Heatmap of Housing Features")
plt.show()

# 10. Features most related to price
print("\nFEATURES MOST CORRELATED WITH PRICE:\n")
print(corr_matrix["price"].sort_values(ascending=False))
