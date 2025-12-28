# ML.5 — Error analysis (qué aprendimos de los baselines)

## Datos usados

- CSV: `capstone/ml/data/tickets.csv`
- `n_total = 3` tickets (datos demo del script `seed.py`)
- Split por tiempo 80/20 → `train=2`, `test=1`

## Resultados de baselines

Comando:
```bash
python capstone/ml/run_baselines.py --data capstone/ml/data/tickets.csv
```

Salida relevante:
```
{'n_total': 3, 'n_train': 2, 'n_test': 1, 'majority': 2}

=== Baseline A (majority) ===
{'accuracy': 0.0, 'underestimation_rate': 0.0, 'macro_f1': 0.0,
 'per_class': {1: {'precision': 0.0, 'recall': 0.0, 'f1': 0.0}, 2: {...}},
 'confusion': {'1->2': 1}}

=== Baseline B (keywords) ===
{'accuracy': 0.0, 'underestimation_rate': 0.0, 'macro_f1': 0.0,
 'per_class': {1: {'precision': 0.0, 'recall': 0.0, 'f1': 0.0}, 2: {...}},
 'confusion': {'1->2': 1}}
```

## Observaciones

1. **Muy pocos datos demo (3 tickets)**
   - No hay forma de evaluar seriamente; esto solo valida la canalización.
   - Necesitamos datos reales (o un dataset sintético más grande) para ML.6+.

2. **Baselines fallan igual**
   - Ambos predicen `severity=2`, porque esa es la clase mayoría en train.
   - El único ticket en test era severidad 1 → ambos se equivocan de la misma forma.

3. **Underestimation_rate = 0**
   - Coincidencia: el error fue “sobre estimar” (predecir 2 cuando la verdad era 1).
   - Con datos reales debemos vigilar la tasa de subestimación; en demo no se ve.

## Próximos pasos

- Recolectar más tickets (idealmente ≥100) antes de entrenar un modelo real.
- Ajustar las reglas del baseline B con más keywords cuando haya más ejemplos.
- Para ML.6 (umbrales), necesitaremos un modelo que entregue probabilidades; por ahora solo documentamos la falta de datos.
