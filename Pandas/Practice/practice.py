import pandas as pd

df = pd.DataFrame(
    {
        "Product": ["Pen", "Pen", "Book", "Book", "Bag", "Bag"],
        "Price": [20, 30, 100, 120, 500, 550],
        "Quantity": [3, 4, 2, 1, 1, 2],
    }
)
df["Total"] = df[df.Price * df.Quantity]
print(df)
