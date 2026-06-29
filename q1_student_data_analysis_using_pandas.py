import pandas as pd

# 1. Create the DataFrame
data = {
    'Name': ['Ali', 'Sara', 'Ahmed', 'Hina'],
    'Age': [20, 21, 19, 22],
    'Marks': [85, 92, 78, 88]
}
df = pd.DataFrame(data)

# 2. Display the first 3 rows
print("First 3 rows:\n", df.head(3))

# 3. Find the average marks
avg_marks = df['Marks'].mean()
print(f"\nAverage Marks: {avg_marks}")

# 4. Display students who scored above 80
print("\nStudents scoring above 80:\n", df[df['Marks'] > 80])

# 5. Sort students by marks in descending order
df_sorted = df.sort_values(by='Marks', ascending=False)
print("\nSorted by marks (descending):\n", df_sorted)

# 6. Add a new column named “Grade”
def assign_grade(marks):
    if marks >= 90: return 'A'
    elif marks >= 80: return 'B'
    else: return 'C'

df['Grade'] = df['Marks'].apply(assign_grade)
print("\nDataFrame with Grades:\n", df)