import pandas as pd
import yaml

params = yaml.safe_load(open("params.yaml"))
input_path = params["data"]["raw"]
output_path = params["data"]["processed"]

# dataset
df = pd.read_csv(input_path)

# eliminar duplicados y nulos
df = df.drop_duplicates()
df = df.dropna()

# guardar datos procesados
df.to_csv(output_path, index=False)
print(f"Datos procesados guardados en {output_path}")