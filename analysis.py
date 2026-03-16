import pandas as pd

data = {
    "product": ["A", "B", "C"],
    "sales": [120, 200, 150]
}

df = pd.DataFrame(data)

total_sales = df["sales"].sum()

print("Total Sales:", total_sales)