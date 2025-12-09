import matplotlib.pyplot as plt
import numpy as np

categories = np.array(["Freshmen", "Sophomores", "Seniors", "Juniors"])
colors = np.array(["yellow", "green", "red", "blue"])
values = np.array([1, 2, 3, 4])
plt.pie(
    values,
    labels=categories,
    autopct="%1.1f%%",
    colors=colors,
    explode=[0, 0.1, 0, 0],
    shadow=True,
    startangle=270,
)
plt.title("HAji College")
plt.show()
