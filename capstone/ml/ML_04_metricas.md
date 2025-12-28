# ML.4 — Métricas (cómo saber si vamos bien)

## Objetivo

Definir métricas claras para medir el sistema de predicción de severidad.

La idea es responder:

- ¿mejoramos respecto a los baselines?
- ¿en qué tipo de errores fallamos?
- ¿estamos cometiendo errores “peligrosos”? (subestimar severidad)

---

## Métricas mínimas (para empezar)

### 1) Accuracy

- “¿cuántas veces predijimos la severidad exacta?”

Útil, pero a veces engaña si hay clases desbalanceadas.

### 2) Matriz de confusión

- te muestra *en qué* severidades te equivocas

Esto es clave para entender el comportamiento del modelo.

### 3) Tasa de subestimación (muy importante en triage)

Si el objetivo del negocio es “no minimizar incidentes graves”:

- **underestimation_rate** = % de casos donde `pred < y_true`

Un modelo que tiene buena accuracy pero subestima mucho puede ser peligroso.

---

## Métricas recomendadas (cuando el dataset crezca)

### 4) Macro F1

- promedia el desempeño por clase
- evita que una clase dominante “oculte” el mal desempeño en clases raras

---

## Interpretación práctica

- Si el baseline por reglas es fuerte, tu primer modelo debe ganarle.
- Si tu modelo gana en accuracy pero empeora underestimation_rate, probablemente no conviene.

---

## En este repo (sin dependencias extra)

El script `[PATH]/capstone/ml/run_baselines.py` calcula:

- accuracy
- matriz de confusión
- underestimation_rate
- precision/recall/F1 por clase + macro promedio

Estas métricas serán el estándar mínimo para comparar baselines vs modelos futuros.
