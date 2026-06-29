import pandas as pd

# 1. Store employee names, departments, and salaries
emp_data = {
    'Name': ['Ali', 'Adil', 'Humza', 'Hamid', 'Kamran'],
    'Department': ['HR', 'IT', 'IT', 'Finance', 'HR'],
    'Salary': [45000, 60000, 55000, 70000, 48000]
}
df_emp = pd.DataFrame(emp_data)

# 2. Display all employees
print("All Employees:\n", df_emp)

# 3. Find the highest salary
max_salary = df_emp['Salary'].max()
print(f"\nHighest Salary: {max_salary}")

# 4. Find employees earning more than 50,000
print("\nEmployees earning > 50,000:\n", df_emp[df_emp['Salary'] > 50000])

# 5. Calculate average salary department-wise
print("\nDepartment-wise Average Salary:\n", df_emp.groupby('Department')['Salary'].mean())

# 6. Save the DataFrame into a CSV file
df_emp.to_csv('employees.csv', index=False)