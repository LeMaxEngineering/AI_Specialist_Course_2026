# ML.1 — Problema, etiqueta y dataset

## Objetivo (en palabras simples)

Queremos que el sistema pueda **estimar la severidad** de un ticket apenas se crea.

- Esto ayuda a priorizar trabajo (qué atender primero).

## Problema de ML (qué entra y qué sale)

- **Entrada (lo que sabemos al inicio del ticket):**
  - `title` (texto corto)
  - `description` (texto)
  - `device_id` (si existe)
  - (opcional) hora/día y otros metadatos disponibles al crear el ticket

- **Salida (lo que queremos predecir):**
  - `severity` (un número entero, por ejemplo `0..3`)

En el repositorio, `severity` ya existe como campo del ticket en la base de datos.

## Etiqueta (la “respuesta correcta”)

La **etiqueta** será `severity`.

Importante: esto asume que `severity` está bien definida y es consistente.

- Si el equipo marca `severity` de forma inconsistente (cada persona con criterio distinto), el modelo aprenderá “ruido”.

## Qué significa “hacerlo bien” (criterio de éxito)

- El modelo debe ser mejor que un baseline simple.
- Debe evitar “hacer trampa” (leakage).
- Debe permitir una política de negocio:
  - si el modelo no está seguro, no decide solo (manda a revisión humana).

## Riesgos típicos (leakage y datos que NO debes usar)

Para predecir severidad al inicio, NO deberíamos usar campos que aparecen después:

- `status` futuro (ej. `resolved`) para predecir severidad
- comentarios que se agregan después (si contienen el diagnóstico final)
- métricas generadas por el sistema luego de investigar

Regla práctica:

- solo usar información disponible **en el momento** de creación del ticket

## Cómo construir el dataset (versión mínima)

### Fuente de datos

- Tabla `tickets`:
  - `id`, `created_at`, `title`, `description`, `device_id`, `severity`

### Dataset mínimo

- 100–1000 tickets reales (ideal)
- si no tienes aún, puedes empezar con:
  - datos demo (para probar el pipeline)
  - luego reemplazar por datos reales

### Formato recomendado

Un archivo tabular (CSV/Parquet) con columnas:

- `ticket_id`
- `created_at`
- `title`
- `description`
- `device_id`
- `severity`

## Split (cómo separar train/test sin engañarte)

Recomendación inicial:

- split por tiempo:
  - train = tickets antiguos
  - test = tickets más nuevos

Motivo:

- simula el mundo real (el futuro es distinto al pasado)

## Baseline recomendado (para comparar)

Antes de un modelo complejo, crea un baseline simple:

- baseline A: “siempre predecir la severidad más común”
- baseline B: reglas por keywords (ej. "offline", "temperature", "alert")

## Próximo paso (ML.2)

- Definir e implementar el baseline y cómo lo mediremos.
