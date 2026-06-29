import pandas as pd
import matplotlib.pyplot as plt

# 1. Read dataset
df = pd.read_csv("covid.csv")

print(df)

# 2. Highest cases day
highest = df.loc[df["Cases"].idxmax()]
print("\nHighest Cases Day:")
print(highest)

# 3. Average cases
average = df["Cases"].mean()
print("Average Cases:", average)

# 4. Create line graph
plt.figure(figsize=(7,4))
plt.plot(df["Date"], df["Cases"], marker="o", color="red")

# 5. Trend analysis
plt.plot(df["Date"],
         df["Cases"].rolling(2).mean(),
         color="blue",
         linestyle="--",
         label="Trend")

plt.title("Daily COVID Cases")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.legend()
plt.xticks(rotation=45)
plt.show()