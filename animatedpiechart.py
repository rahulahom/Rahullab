import matplotlib.pyplot as plt
import matplotlib.animation as animation


labels = ['Python', 'Java', 'C++', 'JavaScript']
sizes = [40, 25, 20, 15]
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen']

fig, ax = plt.subplots()
ax.axis('equal') 


start_angle = 90

def animate(frame):
    ax.clear()
    ax.axis('equal')
    
    
    current_angle = start_angle + frame  
    ax.pie(
        sizes,
        labels=labels,
        colors=colors,
        autopct='%1.1f%%',
        startangle=current_angle
    )
    ax.set_title("Rotating Pie Chart")


ani = animation.FuncAnimation(
    fig,
    animate,
    frames=360,      
    interval=50,     
    repeat=True      
)

plt.show()
