import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random

# Initial data
data = [random.randint(1, 100) for _ in range(50)]

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    
    # Add new random value (simulate live data)
    data.append(random.randint(1, 100))
    
    # Keep only last 50 values
    if len(data) > 50:
        data.pop(0)
    
    ax.hist(data, bins=10, color='skyblue', edgecolor='black')
    ax.set_title("Dynamic Histogram")
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")

ani = animation.FuncAnimation(fig, update, interval=1000)

plt.show()