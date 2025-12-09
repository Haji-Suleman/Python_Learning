import numpy as np
import matplotlib.pyplot as plt

categories = np.array(["Grains", "Fruits", "Vegetables", "Protien", "Diary", "Sweets"])
values = np.array([4, 3, 2, 5, 3, 1])
plt.bar(categories, values, color="skyblue")

plt.title("Daily Consumtion")
plt.xlabel("Food")
plt.ylabel("Quantity")
plt.show()
