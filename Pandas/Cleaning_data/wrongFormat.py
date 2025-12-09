import pandas as pd

df = pd.read_csv("./Cleaning_data/data.csv")
df["Date"] = pd.to_datetime(df["Date"], format="mixed")
for index in df.index:
    if df.loc[index, "Duration"] > 120:
        df.drop(index, inplace=True)

print(df)
