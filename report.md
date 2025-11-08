# Reporte de Resultados — Laboratorio AutoML con DVC

Este reporte resume las métricas obtenidas en cada versión del dataset y analiza cómo las modificaciones progresivas afectaron el rendimiento de los modelos.

---

## Estructura del experimento

- **v1:** Dataset original sin modificaciones  
- **v2:** Limpieza — eliminación de filas duplicadas y nulas  
- **v3:** Ampliación — adición de nuevas observaciones  
- **v4:** Transformación — normalización de variables y eliminación de columnas  

Cada versión fue versionada con DVC y ejecutada mediante el pipeline `preprocess → train → evaluate`.

---

## Métricas comparativas por versión

| Versión | Modelo ganador | Linear (MSE) | Random Forest (MSE) | Gradient Boosting (MSE) |
|----------|----------------|---------------|----------------------|--------------------------|
| v1 | gb | 0.55589 | 0.46151 | 0.29402 |
| v2 | gb | 0.55589 | 0.46350 | 0.29393 |
| v3 | gb | 0.55651 | 0.46976 | 0.28952 |
| v4 | gb | 0.02104 | 0.01805 | 0.01109 |

---

## Análisis de resultados

- En la **versión 2**, la limpieza no modificó drásticamente las métricas, pero redujo levemente el error del modelo `Gradient Boosting`.  
- En la **versión 3**, la ampliación (nuevos registros) permitió mejorar la generalización del modelo, disminuyendo el MSE.  
- En la **versión 4**, la transformación (normalización y eliminación de columnas) generó un cambio sustancial, reduciendo los MSE de todos los modelos, lo que demuestra una mejora significativa del desempeño.

---

## Conclusión

El experimento evidencia que:
1. Las transformaciones progresivas de los datos impactan directamente en la calidad de los modelos.
2. La combinación `Gradient Boosting + datos normalizados` ofrece el mejor rendimiento general.
3. DVC facilita la trazabilidad completa del proceso de machine learning, desde los datos hasta las métricas.

---

### Archivos relevantes

- `dvc.yaml` → definición del pipeline  
- `params.yaml` → parámetros de datos y modelos  
- `metrics.json` → métricas generadas por cada versión  
- `report.md` → este documento  
- `data/` → datasets versionados con DVC  
- `src/` → scripts del pipeline (`preprocess`, `train`, `evaluate`)