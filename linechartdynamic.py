import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random

# Initialize data
x_data = []
y_data = []

fig, ax = plt.subplots()
line, = ax.plot([], [], marker='o', color='blue')

ax.set_xlim(0, 50)   # x-axis limits
ax.set_ylim(0, 100)  # y-axis limits
ax.set_xlabel("Time")
ax.set_ylabel("Value")
ax.set_title("Dynamic Line Chart")

def update(frame):
    # Add new data point
    x_data.append(frame)
    y_data.append(random.randint(0, 100))
    
    # Keep only last 50 points
    if len(x_data) > 50:
        x_data.pop(0)
        y_data.pop(0)
    
    line.set_data(x_data, y_data)
    ax.set_xlim(max(0, frame-50), frame+1)
    return line,

ani = animation.FuncAnimation(fig, update, interval=200)

plt.show()