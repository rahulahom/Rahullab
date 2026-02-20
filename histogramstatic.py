import matplotlib.pyplot as plt

# Sample data
data = [12, 15, 13, 10, 18, 20, 22, 19, 17, 16, 
        14, 15, 18, 21, 23, 25, 24, 19, 17, 16]

# Create histogram
plt.hist(data, bins=5, color='skyblue', edgecolor='black')

# Labels and title
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Static Histogram")

plt.show()