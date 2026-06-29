import pandas as pd
import matplotlib.pyplot as plt

# 1. Read dataset
df = pd.read_csv("gpa.csv").set_index("Student Name")

print(df)

# 2. Average GPA department-wise
avg_gpa = df.groupby("Department")["GPA"].mean()
print("\nAverage GPA by Department")
print(avg_gpa)

# 3. Top-performing department
top = avg_gpa.idxmax()
print("\nTop Performing Department:", top)

# 4. Bar chart
avg_gpa.plot(kind="bar", color="purple")
plt.title("Average GPA by Department")
plt.xlabel("Department")
plt.ylabel("Average GPA")
plt.show()

# 5. Pie chart showing department distribution
dept_count = df["Department"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(dept_count,
        labels=dept_count.index,
        autopct="%1.1f%%",
        startangle=90)
plt.title("Department Distribution")
plt.show()