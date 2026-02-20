import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Random initial data for 4 subplots
np.random.seed(42)
num_points = 20
data = [np.random.rand(num_points, 2) for _ in range(4)]

# 2x2 subplot figure
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle("Unique Dynamic Scatterplot Subplots", fontsize=16)

markers = ['o', '^', 's', 'D']
scatters = []

for i, ax in enumerate(axs.flat):
    x, y = data[i][:, 0], data[i][:, 1]
    colors = x + y  # initial gradient color
    sizes = 50 + 50 * y  # initial size proportional to y
    scat = ax.scatter(x, y, c=colors, s=sizes, marker=markers[i], cmap='viridis', edgecolor='black', alpha=0.8)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_title(f"Plot {i+1}")
    ax.grid(True, linestyle='--', alpha=0.5)
    scatters.append(scat)

def update(frame):
    for i, scat in enumerate(scatters):
        x, y = scat.get_offsets().T
        # Move points
        x += (np.random.rand(len(x)) - 0.5) * 0.03
        y += (np.random.rand(len(y)) - 0.5) * 0.03
        x = np.clip(x, 0, 1)
        y = np.clip(y, 0, 1)
        # Update sizes dynamically
        sizes = 50 + 50 * np.sin(frame/10 + y*2*np.pi)
        # Update colors dynamically based on position
        colors = x + y + np.sin(frame/5)
        scat.set_offsets(np.c_[x, y])
        scat.set_sizes(sizes)
        scat.set_array(colors)
    return scatters

ani = FuncAnimation(fig, update, frames=200, interval=100, blit=True)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()

