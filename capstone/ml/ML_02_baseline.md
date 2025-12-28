# ML.2 — Baseline (primero algo simple)

## Objetivo (en palabras simples)

Antes de construir un “modelo inteligente”, queremos tener una referencia mínima (baseline) para responder:

- ¿Esto realmente mejora algo?

Un baseline es una solución simple que sirve como punto de comparación.

---

## Baseline A — “Siempre la severidad más común”

### Qué es

Si en tus datos la severidad más frecuente es, por ejemplo, `2`, entonces este baseline siempre predice `2`.

### Por qué es útil

- Es muy fácil.
- Te muestra el “piso” mínimo: cualquier modelo real debería ganarle.

### Qué necesitas

- Un conteo de cuántos tickets hay por severidad en el set de entrenamiento.

---

## Baseline B — Reglas por palabras (keywords)

### Qué es

Un conjunto de reglas que miran `title` y `description` y asignan severidad.

Ejemplo de reglas (solo ilustrativas):

- Si aparece `offline` o `down` → severidad 3
- Si aparece `temperature` o `overheat` → severidad 3
- Si aparece `packet loss` o `intermittent` → severidad 2
- Si aparece `warning` → severidad 1
- Si no matchea nada → severidad 1 (o la más común)

### Por qué es útil

- A menudo, en tickets reales, reglas simples ya dan un resultado decente.
- Te obliga a pensar qué señales reales existen en el texto.

---

## Cómo medir un baseline (sin tecnicismos)

Necesitas un conjunto de tickets “de prueba” (test) que NO hayas usado para diseñar reglas.

Medidas simples:

- **Accuracy**: porcentaje de tickets donde le pegaste a la severidad exacta.
- **Matriz de confusión** (opcional): te muestra en qué severidades te equivocas.

Si tu negocio valora más no subestimar severidad:

- agrega una medida: “% de veces que predecimos MENOR severidad que la real”.

---

## Checklist anti-autoengaño

- No ajustes las reglas mirando el set de test.
- Si cambias reglas, vuelve a medir en un test que no hayas usado.

---

## Próximo paso (ML.3)

- Definir split correcto (por tiempo) y evitar leakage.
