# Laboratorio 1 — AutoML con DVC

Este proyecto implementa un flujo completo de Machine Learning gestionado con **Git** y **DVC (Data Version Control)**.  
El objetivo es demostrar cómo las **modificaciones progresivas de un dataset** (limpieza, ampliación y transformación) impactan el rendimiento de distintos modelos, asegurando **reproducibilidad total** en cada fase.

---

## Requerimientos

- Python 3.10 o superior  
- Git  
- DVC  
- Librerías necesarias:
  ```bash
  pip install pandas scikit-learn pyyaml

---

## Ejecución del pipeline

Clonar el repositorio: 
- git clone <URL_DEL_REPOSITORIO>
- cd laboratorio_automl

Crear y activar el entorno virtual: 
- python3 -m venv venv
- source venv/bin/activate

Instalar dependencias:
- pip install pandas scikit-learn pyyaml

Reproducir el pipeline completo:
- dvc repro

Ver las métricas actuales:
- dvc metrics show

Comparar métricas entre versiones
- dvc metrics diff v1 v4

---

## Estructura del experimento

- **v1:** Dataset original sin modificaciones  
- **v2:** Limpieza — eliminación de filas duplicadas y nulas  
- **v3:** Ampliación — adición de nuevas observaciones  
- **v4:** Transformación — normalización de variables y eliminación de columnas  

---

## Métricas comparativas por versión

| Versión | Modelo ganador | Linear (MSE) | Random Forest (MSE) | Gradient Boosting (MSE) |
|----------|----------------|---------------|----------------------|--------------------------|
| v1 | gb | 0.55589 | 0.46151 | 0.29402 |
| v2 | gb | 0.55589 | 0.46350 | 0.29393 |
| v3 | gb | 0.55651 | 0.46976 | 0.28952 |
| v4 | gb | 0.02104 | 0.01805 | 0.01109 |

---

## Interpretación

- Limpieza (v2): redujo ligeramente el error del modelo Gradient Boosting, mejorando la calidad de los datos.
- Ampliación (v3): aumentó el número de registros, mejorando la generalización del modelo.
- Transformación (v4): normalizó los datos, lo que redujo drásticamente el MSE en todos los modelos.
- Modelo más consistente: Gradient Boosting (gb) mantuvo el mejor rendimiento en todas las versiones.