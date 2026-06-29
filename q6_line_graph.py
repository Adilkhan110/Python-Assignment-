import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
temps = [15, 18, 23, 28, 33, 38]

# 1, 2 & 6. Plot with markers
plt.plot(months, temps, marker='o', color='b', linestyle='-')

# 3 & 4. Add title and axis labels
plt.title('Monthly Temperatures')
plt.xlabel('Months')
plt.ylabel('Temperature (°C)')

# 5. Add grid
plt.grid(True)

plt.show()