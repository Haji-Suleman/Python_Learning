import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv("./Matplotlib/pandas.csv")
count_type = df["Type1"].value_counts(ascending=True)
plt.barh(count_type.index, count_type.values, color="#2999b3", edgecolor="black")
plt.title("# of Pokemon by Primary Type")
plt.xlabel("Count")
plt.ylabel("Type")
plt.tight_layout()
plt.show()
                                                                                