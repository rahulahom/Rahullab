import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np


categories = ['Python', 'Java', 'C++', 'JavaScript']
final_values = [40, 25, 20, 15]
colors = ['skyblue', 'lightcoral', 'lightgreen', 'lightskyblue']

fig, ax = plt.subplots()
bars = ax.bar(categories, [0]*len(categories), color=colors)  
ax.set_ylim(0, max(final_values) + 10)
ax.set_ylabel("Popularity")
ax.set_title("Dynamic Animated Bar Chart")

def animate(frame):
    progress = frame / 100  
    for bar, final in zip(bars, final_values):
        bar.set_height(final * progress)  
    return bars

ani = animation.FuncAnimation(
    fig,
    animate,
    frames=101,  
    interval=50,  
    repeat=False
)

plt.show()
