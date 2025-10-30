import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Create line plot
plt.plot(x, y, marker='o', color='b', label="y = 2x")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.title("Test Plot")
plt.legend()

# Show the plot
plt.show()
