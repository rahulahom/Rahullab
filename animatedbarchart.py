import matplotlib.pyplot as plt

languages = ['Python', 'Java', 'C++', 'JavaScript']
popularity = [40, 25, 20, 15]


plt.bar(languages, popularity, color='skyblue')

plt.xlabel("Programming Languages")
plt.ylabel("Popularity")
plt.title("Programming Language Popularity")

plt.show()
    