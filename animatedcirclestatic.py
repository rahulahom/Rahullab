import matplotlib.pyplot as plt

fig, ax = plt.subplots()

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)


circle = plt.Circle((5, 5), 0.5)
ax.add_patch(circle)

plt.title("Static Circle")
plt.show()
