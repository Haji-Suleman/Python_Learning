import pandas as pd

data = pd.read_csv("./Cleaning_data/data.csv")
x_mean = data["Calories"].mean()
x_median = data["Calories"].median()
x_mode = data["Calories"].mode()[0]
data.dropna(subset=["Date"], inplace=True)
print(data)
# Empty Cells
# Empty cells can potentially give you a wrong result when you analyze data.
