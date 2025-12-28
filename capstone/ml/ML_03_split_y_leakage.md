# ML.3 — Split correcto y leakage

## Objetivo

Separar tus datos en **entrenamiento** y **evaluación** de forma realista, para no engañarte.

Dos cosas que arruinan proyectos de ML muy seguido:

- un split mal hecho (train y test mezclan “pasado y futuro”)
- leakage (usar información que *no existiría* en el momento de predecir)

---

## Split recomendado (práctico): por tiempo

Si el modelo se usará para predecir la severidad de tickets **nuevos**, lo correcto es simular el futuro:

- **train**: tickets más antiguos
- **test**: tickets más recientes

Beneficio:

- mide qué tan bien generaliza el modelo cuando cambian patrones (equipos, dispositivos, temporadas, etc.)

Regla simple:

- ordena por `created_at`
- usa, por ejemplo, 80% train / 20% test (o una fecha de corte)

---

## Qué es leakage (explicación simple)

Leakage es cuando el modelo “ve el futuro” sin querer.

Ejemplos típicos en tickets:

- usar `status` (o su valor final) para predecir `severity`
- usar `updated_at` (cuando se actualiza el ticket) si ese timestamp depende de acciones posteriores
- usar comentarios (`ticket_comments`) si esos comentarios se escriben después de investigar
- usar textos o campos generados por un humano como “diagnóstico final”

Regla práctica:

- **solo puedes usar información disponible en el momento de creación** del ticket

---

## Dataset mínimo permitido para el primer modelo

Columnas recomendadas (mínimas):

- `ticket_id`
- `created_at`
- `title`
- `description`
- `device_id`
- `severity` (etiqueta)

---

## Procedimiento reproducible (en este repo)

1) Exportar dataset desde la DB (tabla `tickets`):

- Script: `[PATH]/capstone/ml/export_dataset_from_db.py`

2) Hacer split por tiempo y ejecutar baselines:

- Script: `[PATH]/capstone/ml/run_baselines.py`

---

## Resultado esperado

Al finalizar ML.3 deberías tener:

- un dataset exportado
- un split por tiempo
- baselines medidos en un test “futuro”

Eso deja el proyecto listo para ML.4 (métricas).
