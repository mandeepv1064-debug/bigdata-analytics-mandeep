import pandas as pd

df = pd.read_csv("data/data.csv")
print("Total rows:", len(df))
print("Sum:", df['value'].sum())
print("Average:", df['value'].mean())
