import pandas as pd
import matplotlib.pyplot as plt

# Create DataFrame
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Printer"],
    "Sales": [50000, 70000, 30000, 20000]
}

df = pd.DataFrame(data)

print(df)

# 1. Calculate total sales
total_sales = df["Sales"].sum()
print("Total Sales:", total_sales)

# 2. Find best-selling product
best = df.loc[df["Sales"].idxmax()]
print("\nBest Selling Product:")
print(best)

# 3. Create bar chart
plt.figure(figsize=(6,4))
plt.bar(df["Product"], df["Sales"], color="orange")
plt.title("Product Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

# 4. Create pie chart
plt.figure(figsize=(6,6))
plt.pie(df["Sales"],
        labels=df["Product"],
        autopct="%1.1f%%",
        startangle=90)
plt.title("Sales Distribution")
plt.show()

# 5. Display sales percentages
df["Percentage"] = (df["Sales"] / total_sales) * 100
print("\nSales Percentages")
print(df)