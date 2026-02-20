import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random

# Initial static vertices
vertices = [[2, 3], [5, 2], [4, 6], [1, 5]]

fig, ax = plt.subplots()
scatter = ax.scatter([], [], color='red')
line, = ax.plot([], [], color='blue')  # connect vertices

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_title("Dynamic Vertices")

def update(frame):
    # Move each vertex slightly
    for v in vertices:
        v[0] += random.uniform(-0.2, 0.2)
        v[1] += random.uniform(-0.2, 0.2)

        # Keep vertices inside bounds
        v[0] = max(0, min(10, v[0]))
        v[1] = max(0, min(10, v[1]))

    # Update scatter points
    scatter.set_offsets(vertices)

    # Update connecting line (polygon)
    x = [v[0] for v in vertices] + [vertices[0][0]]
    y = [v[1] for v in vertices] + [vertices[0][1]]
    line.set_data(x, y)

    return scatter, line

ani = animation.FuncAnimation(fig, update, interval=200)

plt.show()