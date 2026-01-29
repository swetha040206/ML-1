# SCENARIO 4: Banking Customer Data Analysis 
print("Swetha 24BAD123")
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset correctly (TAB separated)
file_path = r"C:\Users\Swetha Palanivelu\OneDrive - Kumaraguru College of Technology\Desktop\PY\marketing_campaign.csv"
df = pd.read_csv(file_path, sep="\t")

# Verify structure
print("COLUMNS:\n", df.columns)
print("\nINFO:")
df.info()

# Check missing values
print("\nMISSING VALUES:\n", df.isnull().sum())

# Basic statistics
print("\nDESCRIBE:\n", df.describe())

# Age calculation
df["Age"] = 2024 - df["Year_Birth"]

# Bar plot – Age distribution
plt.figure()
df["Age"].value_counts().sort_index().plot(kind="bar")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.title("Age Distribution")
plt.show()

# Box plot – Income
plt.figure()
plt.boxplot(df["Income"].dropna())
plt.ylabel("Income")
plt.title("Income Distribution")
plt.show()

# Total spending calculation
df["Total_Spending"] = (
    df["MntWines"] +
    df["MntFruits"] +
    df["MntMeatProducts"] +
    df["MntFishProducts"] +
    df["MntSweetProducts"] +
    df["MntGoldProds"]
)

# Histogram – Spending pattern
plt.figure()
plt.hist(df["Total_Spending"], bins=20)
plt.xlabel("Total Spending")
plt.ylabel("Frequency")
plt.title("Customer Spending Pattern")
plt.show()

# Box plot – Spending
plt.figure()
plt.boxplot(df["Total_Spending"])
plt.ylabel("Total Spending")
plt.title("Spending Distribution")
plt.show()
