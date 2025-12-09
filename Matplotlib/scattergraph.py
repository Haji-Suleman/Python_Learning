import matplotlib.pyplot as plt
import numpy as np

x1 = np.array([0, 1, 1, 2, 3, 4, 5, 7, 7, 8])  # Hour studied
y1 = np.array([55, 60, 65, 62, 68, 70, 75, 78, 85, 87])  # Grades
x2 = np.array([0, 2, 2, 1, 4, 4, 7, 8, 9, 10])  # Hour studied
y2 = np.array([52, 63, 66, 64, 58, 30, 65, 88, 95, 97])  # Grades
plt.scatter(x1, y1, color="skyblue", alpha=0.5, s=200, label="Class A")
plt.scatter(x2, y2, color="red", alpha=0.5, s=200, label="Class B")

plt.title("Test Scores")
plt.xlabel("Hour Studied")
plt.ylabel("Grades")
plt.legend()
plt.show()
