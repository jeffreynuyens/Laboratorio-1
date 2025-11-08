import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("data/dataset_v3.csv")
scaler = MinMaxScaler()
num_cols = df.select_dtypes("number").columns
df[num_cols] = scaler.fit_transform(df[num_cols])

if "AveBedrms" in df.columns:
    df = df.drop(columns=["AveBedrms"])

df.to_csv("data/dataset_v4.csv", index=False)
print("Dataset v4 creado (normalización y transformación aplicada).")