import json

metrics = json.load(open("metrics.json"))

print("\nResultados finales del experimento:")
for model, mse in metrics["results"].items():
    print(f"  - {model}: MSE = {mse:.4f}")

print(f"\nMejor modelo: {metrics['best_model']} con MSE = {metrics['results'][metrics['best_model']]:.4f}")