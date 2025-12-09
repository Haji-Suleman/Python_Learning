import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 20, 30, 40])
y2 = np.array([17, 8, 10, 30])
y3 = np.array([23, 25, 14, 10])
line_style = dict(
    marker=".",
    markersize=29,
    markerfacecolor="red",
    markeredgecolor="red",
    linestyle="solid",
    linewidth=2,
)
plt.title("Class size", fontsize=20, family="Arial", fontweight="bold", color="green")
plt.xlabel("Year", fontsize=20, family="Arial", color="#34e8eb")
plt.ylabel("Student", fontsize=20, family="Arial", color="#34e8eb")

plt.plot(x, y1, color="blue", **line_style)
plt.plot(x, y2, color="green", **line_style)
plt.plot(x, y3, color="red", **line_style, label="class")
plt.xticks(x)
plt.tick_params(axis="both", color="#00fbff")
plt.legend(
    
)
plt.show()
