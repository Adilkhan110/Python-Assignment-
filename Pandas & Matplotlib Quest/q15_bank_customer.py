import pandas as pd
import matplotlib.pyplot as plt

# 1. Read dataset
df = pd.read_csv("bank.csv").set_index("Customer Name")

print(df)

# 2. Average balance
average = df["Balance"].mean()
print("Average Balance:", average)

# 3. Customers older than 30
older = df[df["Age"] > 30]
print("\nCustomers Older Than 30")
print(older)

# 4. Histogram of balances
plt.figure(figsize=(6,4))
plt.hist(df["Balance"], bins=5, color="green")
plt.title("Balance Distribution")
plt.xlabel("Balance")
plt.ylabel("Frequency")
plt.show()

# 5. Scatter plot
plt.figure(figsize=(6,4))
plt.scatter(df["Age"], df["Balance"], color="red")
plt.title("Age vs Balance")
plt.xlabel("Age")
plt.ylabel("Balance")
plt.show()