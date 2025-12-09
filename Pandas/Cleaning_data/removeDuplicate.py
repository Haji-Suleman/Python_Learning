import pandas as pd

data = pd.read_csv("./Cleaning_data/data.csv")
data.drop_duplicates(inplace=True)
print(data)
