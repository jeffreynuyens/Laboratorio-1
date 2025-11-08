import pandas as pd

df = pd.read_csv("data/dataset_v1.csv")
df = df.drop_duplicates()
df = df.dropna()
df.to_csv("data/dataset_v2.csv", index=False)
print("Dataset v2 creado")