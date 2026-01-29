# SCENARIO 2: Hospital Patient Records Analysis
print("Swetha 24BAD123")

# 1. Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# 2. Load the dataset into Pandas
file_path = r"C:\Users\Swetha Palanivelu\OneDrive - Kumaraguru College of Technology\Desktop\PY\diabetes.csv"
df = pd.read_csv(file_path)

# 3. Explore data structure
print("HEAD:\n", df.head())
print("\nINFO:")
df.info()
print("\nDESCRIBE:\n", df.describe())

# 4. Check for missing values
print("\nMISSING VALUES:\n", df.isnull().sum())

# 5. Histogram – Glucose level distribution
plt.figure()
plt.hist(df["Glucose"], bins=20)
plt.xlabel("Glucose Level")
plt.ylabel("Frequency")
plt.title("Glucose Level Distribution")
plt.show()

# 6. Histogram – Age distribution
plt.figure()
plt.hist(df["Age"], bins=15)
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")
plt.show()

# 7. Boxplot – Glucose levels
plt.figure()
plt.boxplot(df["Glucose"])
plt.ylabel("Glucose Level")
plt.title("Boxplot of Glucose Levels")
plt.show()

# 8. Boxplot – Age
plt.figure()
plt.boxplot(df["Age"])
plt.ylabel("Age")
plt.title("Boxplot of Age")
plt.show()

# 9. Identifying patterns in health metrics
# Checking zero values which indicate missing health data
health_metrics = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
print("\nZERO VALUES COUNT (Possible Missing Data):")
for col in health_metrics:
    print(col, ":", (df[col] == 0).sum())
