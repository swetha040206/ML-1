# IN-LAB TASKS: E-commerce Sales Data Analysis
print("Swetha 24BAD123")

# 1. Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt

# 2. Load the dataset into a Pandas DataFrame
file_path = r"C:\Users\Swetha Palanivelu\OneDrive - Kumaraguru College of Technology\Desktop\PY\data.csv"
df = pd.read_csv(file_path, encoding="ISO-8859-1")

# 3. Inspect the dataset
print("HEAD:\n", df.head())
print("\nTAIL:\n", df.tail())
print("\nINFO:")
df.info()
print("\nDESCRIBE:\n", df.describe())

# 4. Check for missing values
print("\nMISSING VALUES:\n", df.isnull().sum())

# 5. Data preparation for visualization
# Total sales per product (Quantity * UnitPrice)
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

sales_per_product = df.groupby("Description")["TotalSales"].sum().sort_values(ascending=False).head(10)

# 6. Bar chart – Top 10 products by sales
plt.figure()
sales_per_product.plot(kind="bar")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.title("Top 10 Products by Sales")
plt.tight_layout()
plt.show()

# 7. Line chart – Sales trend over time
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
sales_over_time = df.groupby(df["InvoiceDate"].dt.to_period("M"))["TotalSales"].sum()

plt.figure()
sales_over_time.plot()
plt.xlabel("Time (Month)")
plt.ylabel("Total Sales")
plt.title("Sales Trend Over Time")
plt.tight_layout()
plt.show()

