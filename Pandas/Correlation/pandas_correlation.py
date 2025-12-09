cimport pandas as pd

pd.options.display.max_rows = 4
df = pd.read_csv("./Correlation/data.csv")

print(df.corr())
print(df)
