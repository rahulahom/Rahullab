import matplotlib.pyplot as plt
import numpy as np

# Generate random data for 4 subplots
np.random.seed(0)
data = [np.random.rand(15, 2) for _ in range(4)]

# 2x2 subplot figure
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle("Unique Static Scatterplot Subplots", fontsize=16)

# Custom styles for each subplot
colors = ['red', 'blue', 'green', 'purple']
markers = ['o', '^', 's', 'D']
sizes = [50, 80, 120, 60]

for i, ax in enumerate(axs.flat):
    x, y = data[i][:, 0], data[i][:, 1]
    ax.scatter(x, y, c=colors[i], s=sizes[i], marker=markers[i], alpha=0.7, edgecolor='black')
    ax.set_title(f"Plot {i+1}")
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout(rect=[0, 0, 1, 0.96])  # Leave space for the main title
plt.show()
