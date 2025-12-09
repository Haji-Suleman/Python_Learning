import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset("tips")

# sns.jointplot(x="total_bill",  y="tip", data=tips, kind="resid")
# sns.pairplot(tips, hue="size", palette="rainbow")
# sns.countplot(y=tips["smoker"], hue=tips["sex"])
# sns.barplot(x=tips["sex"], y=tips["tip"])
# sns.boxplot(data=tips, x="tip", y="day", palette="rainbow")
# sns.violinplot(x="day", y="total_bill", data=tips)
# sns.stripplot(x="day", y="total_bill", data=tips)
# sns.swarmplot(x="day", y="total_bill", data=tips)


sns.violinplot(x="day", y="total_bill", data=tips)
sns.swarmplot(x="day", y="total_bill", data=tips)

plt.show()
