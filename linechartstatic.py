import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

# Create line chart
plt.plot(x, y, marker='o', color='blue')

# Labels and title
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Static Line Chart")

plt.grid(True)

plt.show()