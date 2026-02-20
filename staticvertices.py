import matplotlib.pyplot as plt

# Define vertices (x, y)
vertices = [(1, 1), (3, 2), (4, 5), (2, 6), (5, 3)]

# Separate x and y coordinates
x = [v[0] for v in vertices]
y = [v[1] for v in vertices]

# Plot vertices as points
plt.scatter(x, y, color='red', s=100)  # s = size of points

# Optional: add labels for each vertex
for i, (xi, yi) in enumerate(vertices):
    plt.text(xi + 0.1, yi + 0.1, f"V{i+1}", fontsize=12)

# Optional: connect vertices to form a polygon
plt.plot(x + [x[0]], y + [y[0]], color='blue', linestyle='--')

# Set labels and title
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Static Vertices Graph")
plt.grid(True)

# Show the plot
plt.show()