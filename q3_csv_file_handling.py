import pandas as pd

# 1. Read the CSV file using Pandas
df_students = pd.read_csv('students.csv')

# 2. Display all records
print("All Records:\n", df_students)

# 3. Display only Name and Marks columns
print("\nNames and Marks:\n", df_students[['Name','Marks']])

# 4. Find the highest scorer
highest_scorer = df_students.loc[df_students['Marks'].idxmax()]
print(f"\nHighest Scorer:\n{highest_scorer}")

# 5. Calculate average marks
print(f"\nAverage Marks: {df_students['Marks'].mean()}")

# 6. Save students scoring above 80 marks into a new CSV file
df_above_80 = df_students[df_students['Marks'] > 80]
df_above_80.to_csv('high_scorers.csv', index=False)