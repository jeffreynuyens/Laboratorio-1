import yaml
import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error

params = yaml.safe_load(open("params.yaml"))
df = pd.read_csv(params["data"]["processed"])

target = params["target"]
X = df.drop(target, axis=1)
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    "linear": LinearRegression(),
    "rf": RandomForestRegressor(**params["models"]["rf"]),
    "gb": GradientBoostingRegressor(**params["models"]["gb"])
}

results = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    mse = mean_squared_error(y_test, preds)
    results[name] = mse

best_model = min(results, key=results.get)

json.dump({"best_model": best_model, "results": results}, open("metrics.json", "w"), indent=4)
print(f"Mejor modelo: {best_model}")