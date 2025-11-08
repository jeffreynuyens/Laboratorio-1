import pandas as pd

df = pd.read_csv("data/dataset_v2.csv")
new_rows = df.sample(10, random_state=42).copy()
for col in new_rows.select_dtypes("number"):
    new_rows[col] = new_rows[col] * 1.05

df_expanded = pd.concat([df, new_rows], ignore_index=True)
df_expanded.to_csv("data/dataset_v3.csv", index=False)
print("Dataset v3 creado (10 nuevas observaciones añadidas).")