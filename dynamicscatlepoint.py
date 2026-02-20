import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Sample data: random points
np.random.seed(42)
x = np.random.rand(20)
y = np.random.rand(20)

fig, ax = plt.subplots()
scat = ax.scatter(x, y, c='red', s=50)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_title("Dynamic Animated Scatterplot")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")

def update(frame):
    # Move points slightly each frame
    global x, y
    x += (np.random.rand(20) - 0.5) * 0.05
    y += (np.random.rand(20) - 0.5) * 0.05
    x = np.clip(x, 0, 1)
    y = np.clip(y, 0, 1)
    scat.set_offsets(np.c_[x, y])
    return scat,

ani = FuncAnimation(fig, update, frames=100, interval=200, blit=True)

plt.show()
