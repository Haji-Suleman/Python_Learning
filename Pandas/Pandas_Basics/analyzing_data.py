import pandas as pd

fruitData = pd.read_csv("./diamonds.csv")
df = pd.DataFrame(fruitData)

## head is used fro printing any thing from the top
## tail is used fro printing any thing from the bottom
## info gives us more information about the data set

# print(df.head(4))

# print(df.tail(3))
