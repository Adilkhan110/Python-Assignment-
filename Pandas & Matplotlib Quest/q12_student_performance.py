import pandas as pd
import matplotlib.pyplot as plt

# 1. Create DataFrame
data = {
    "Student": ["Ali", "Sara", "Ahmed", "Hina"],
    "Marks": [85, 92, 78, 88]
}

df = pd.DataFrame(data)

print(df)

# 2. Find average marks
average = df["Marks"].mean()
print("Average Marks:", average)

# 3. Find highest scorer
highest = df.loc[df["Marks"].idxmax()]
print("\nHighest Scorer:")
print(highest)

# 4. Create bar chart
plt.figure(figsize=(6,4))
plt.bar(df["Student"], df["Marks"], color="skyblue")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

# 5. Save chart as image
plt.savefig("student_marks.png")
plt.show()