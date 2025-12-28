# Progreso del curso — Especialista en IA (ML + GenAI en Producción)

## Propósito

Este archivo sirve para:

- marcar avance por lecciones y entregables
- dejar una bitácora de sesiones (qué se hizo, qué se aprendió, qué quedó pendiente)
- mantener el curso ejecutable y verificable en el repo

---

## Estado general

- Fecha de inicio: (completa cuando quieras)
- Ritmo objetivo: 8h/semana (ajustable)

---

## Procedimiento rápido: datos demo listos

1. **Levanta Postgres** (desde `[PATH]/capstone`):
   ```powershell
   cd capstone
   docker compose up -d postgres
   ```
2. **Prep API** (dentro de `[PATH]/capstone/api`):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   alembic upgrade head
   python -m scripts.seed --reset
   ```
   > Tip: ejecutar el seed como módulo (`python -m scripts.seed`) evita errores de import (`ModuleNotFoundError: app`).
3. **Exporta dataset para ML** (volver a la raíz `[PATH]`):
   ```powershell
   cd d:\cg\Cursos\AI_specialist
   python capstone/ml/export_dataset_from_db.py --out capstone/ml/data/tickets.csv
   ```
   - El script imprime `{'exported_tickets': N, 'out': '...'}` cuando termina.
4. **Corre baselines** (opcional inmediato):
   ```powershell
   python capstone/ml/run_baselines.py --data capstone/ml/data/tickets.csv
   ```

Con estos pasos la Parte II del curso queda lista para ejecutarse sin errores de conexión ni rutas.

---

## Checklist de progreso (marcar con [x])

### Parte I — Fundamentos de IA

- [x] IA.1 — IA vs ML vs DL vs LLM
- [x] IA.2 — Tokens, embeddings y por qué importan
- [x] IA.3 — Entrenamiento vs inferencia
- [x] IA.4 — RAG vs Fine-tuning
- [x] IA.5 — Ejercicios
- [x] IA.6 — Prompting como ingeniería
- [x] IA.7 — RAG desde cero
- [x] IA.8 — Prompt Injection
- [x] IA.9 — Evals mínimos
- [x] IA.10 — Thin slice GenAI “bien hecho”

### Parte II — ML clásico práctico

- [ ] ML.1 — Problema, etiquetas y dataset
- [ ] ML.2 — Baseline primero
- [ ] ML.3 — Split correcto y leakage
- [ ] ML.4 — Métricas
- [ ] ML.5 — Error analysis
- [ ] ML.6 — Umbrales y calibración
- [ ] ML.7 — Despliegue (batch/online)
- [ ] ML.8 — Monitoreo y drift
- [ ] ML.9 — Entregable Parte II

### Parte III — LLM Engineering en producción

- [ ] LLM.1 — Prompting (reglas prácticas)
- [ ] LLM.2 — JSON y validación
- [ ] LLM.3 — Embeddings
- [ ] LLM.4 — Chunking
- [ ] LLM.5 — Calidad de retrieval
- [ ] LLM.6 — RAG con evidencia y citas
- [ ] LLM.7 — Agentes y herramientas
- [ ] LLM.8 — Seguridad mínima
- [ ] LLM.9 — Evals
- [ ] LLM.10 — Entregable Parte III

### Parte IV — Capstone end-to-end

- [ ] CAP.1 — Thin slice end-to-end
- [ ] CAP.2 — Datos y telemetría
- [ ] CAP.3 — ML para triage
- [ ] CAP.4 — Base de conocimiento (docs → index)
- [ ] CAP.5 — Endpoint RAG
- [ ] CAP.6 — Agente ITSM
- [ ] CAP.7 — Observabilidad/hardening
- [ ] CAP.8 — Demo final y rúbrica

---

## Bitácora de sesiones

### Sesión 1 — (fecha)

- Objetivo: empezar la ejecución del curso y dejar un mecanismo de seguimiento.
- Hecho:
  - Se creó este archivo de progreso.
  - Se creó la carpeta de entregables de ML: `[PATH]/capstone/ml/`.
  - Se creó el entregable ML.1 (definición de problema/etiqueta/dataset):
    - `[PATH]/capstone/ml/ML_01_problema_etiqueta_dataset.md`
- Aprendizajes:
  - Para ML clásico, lo primero es definir bien la etiqueta y evitar leakage (no usar información del futuro).
- Pendientes:
  - Completar ML.2 (baseline) y elegir métricas para ML.4.

### Sesión 2 — (fecha)

- Objetivo: definir baselines para comparar cualquier modelo futuro.
- Hecho:
  - Se creó el entregable ML.2 (baselines y cómo medirlos):
    - `[PATH]/capstone/ml/ML_02_baseline.md`
- Aprendizajes:
  - Un baseline simple evita perder tiempo: si tu modelo no le gana, no vale la pena.
- Pendientes:
  - ML.3: definir split (por tiempo) y reglas anti-leakage.

### Sesión 3 — (fecha)

- Objetivo: dejar el split correcto y las métricas mínimas estandarizadas.
- Hecho:
  - Se creó el entregable ML.3 (split por tiempo + leakage):
    - `[PATH]/capstone/ml/ML_03_split_y_leakage.md`
  - Se creó el entregable ML.4 (métricas mínimas):
    - `[PATH]/capstone/ml/ML_04_metricas.md`
  - Se agregaron scripts mínimos para ejecutar el pipeline:
    - Exportar dataset desde DB: `[PATH]/capstone/ml/export_dataset_from_db.py`
    - Correr baselines + métricas: `[PATH]/capstone/ml/run_baselines.py`
- Aprendizajes:
  - El split por tiempo y la tasa de subestimación son claves para no autoengañarnos en triage.
- Pendientes:
  - ML.5: error analysis y mejoras iterativas de reglas/features.

### Sesión 4 — (fecha)

- Objetivo: ejecutar baselines y documentar el error analysis (ML.5).
- Hecho:
  - Se corrió `python capstone/ml/run_baselines.py --data capstone/ml/data/tickets.csv`.
  - Se creó el entregable ML.5 con los resultados y conclusiones:
    - `[PATH]/capstone/ml/ML_05_error_analysis.md`
- Aprendizajes:
  - Con 3 tickets demo, los baselines no sirven para evaluar; necesitamos más datos reales antes de ML.6.
- Pendientes:
  - Recolectar dataset más grande y avanzar con ML.6 (umbrales + política de confianza).

### Sesión 5 — (fecha)

- Objetivo: iniciar la ejecución de la Parte I (IA.1).
- Hecho:
  - Se revisó y practicó IA.1, tomando notas en:
    - `[PATH]/esp/curso/parte_I/IA_01_nota.md`
- Aprendizajes:
  - Quedó reforzada la relación jerárquica IA ⊃ ML ⊃ DL ⊃ LLM y se contrastó IA tradicional vs ML con ejemplos cotidianos.
- Pendientes:
  - IA.2 — tokens/embeddings y registrar la siguiente sesión.

### Sesión 6 — (fecha)

- Objetivo: cubrir IA.2 (tokens y embeddings) con enfoque práctico.
- Hecho:
  - Se reescribió la lección y la nota con narrativa humana, checklist y ejemplo guiado:
    - `[PATH]/esp/libro.md` sección **IA.2**
    - `[PATH]/esp/curso/parte_I/IA_02_nota.md`
- Aprendizajes:
  - Medir tokens ayuda a controlar costos de LLM y visualizar embeddings como “mapas” permite agrupar incidentes aunque cambie la redacción, preparando búsqueda semántica y RAG.
- Pendientes:
  - IA.3 — entrenamiento vs inferencia.

### Sesión 7 — (fecha)

- Objetivo: aclarar la diferencia entre entrenamiento e inferencia (IA.3).
- Hecho:
  - Se creó la nota pedagógica IA.3:
    - `[PATH]/esp/curso/parte_I/IA_03_nota.md`
- Aprendizajes:
  - Entrenar = ajustar parámetros con datos; inferir = usar el modelo ya aprendido. En el capstone entrenamos modelos clásicos pequeños y orquestamos inferencias de LLMs.
- Pendientes:
  - IA.4 — RAG vs Fine-tuning.

### Sesión 8 — (fecha)

- Objetivo: decidir correctamente entre RAG y fine-tuning (IA.4).
- Hecho:
  - Se documentó la comparativa y regla práctica:
    - `[PATH]/esp/curso/parte_I/IA_04_nota.md`
- Aprendizajes:
  - RAG es ideal para conocimiento cambiante y citable; fine-tuning para fijar formato/comportamiento con datos estables.
- Pendientes:
  - IA.5 — ejercicios integradores.

### Sesión 9 — (fecha)

- Objetivo: aplicar lo aprendido en IA.1–IA.4 a casos reales (IA.5).
- Hecho:
  - Se preparó la guía de ejercicios y ejemplos:
    - `[PATH]/esp/curso/parte_I/IA_05_nota.md`
- Aprendizajes:
  - Identificamos cuándo usar ML clásico, LLM puro o LLM+RAG y cómo justificar cada decisión.
- Pendientes:
  - IA.6 — prompting como ingeniería.

### Sesión 10 — (fecha)

- Objetivo: tratar el prompting como ingeniería (IA.6).
- Hecho:
  - Se creó la plantilla de prompting estructurado:
    - `[PATH]/esp/curso/parte_I/IA_06_nota.md`
- Aprendizajes:
  - Un prompt debe incluir rol, contexto, formato, ejemplos y reglas claras; se itera y se versiona igual que código.
- Pendientes:
  - IA.7 — RAG desde cero.

### Sesión 11 — (fecha)

- Objetivo: entender el pipeline completo de RAG (IA.7).
- Hecho:
  - Se documentó el flujo paso a paso y el ejercicio usando `rag_minimal.py`:
    - `[PATH]/esp/curso/parte_I/IA_07_nota.md`
- Aprendizajes:
  - RAG implica pipeline completo (chunking, embeddings, vector DB, retrieval, prompt con evidencia) y requiere políticas de “sin evidencia”.
- Pendientes:
  - IA.8 — Prompt Injection.

### Sesión 12 — (fecha)

- Objetivo: entender ataques de prompt injection y defensas mínimas (IA.8).
- Hecho:
  - Se documentó la guía anti-injection:
    - `[PATH]/esp/curso/parte_I/IA_08_nota.md`
- Aprendizajes:
  - Los documentos y usuarios pueden “reprogramar” el LLM; mitigamos separando instrucciones, filtrando evidencia y agregando reglas guardrails.
- Pendientes:
  - IA.9 — evals mínimos.

### Sesión 13 — (fecha)

- Objetivo: definir evals mínimos para ML clásico y RAG/LLM (IA.9).
- Hecho:
  - Se creó la nota con la guía de evals:
    - `[PATH]/esp/curso/parte_I/IA_09_nota.md`
- Aprendizajes:
  - Cada cambio en prompts/modelos requiere un set pequeño de casos con métricas de calidad, groundedness y costo.
- Pendientes:
  - IA.10 — thin slice GenAI “bien hecho”.

### Sesión 14 — (fecha)

- Objetivo: definir el thin slice GenAI “bien hecho” (IA.10).
- Hecho:
  - Se creó la guía para construir la demo mínima sólida:
    - `[PATH]/esp/curso/parte_I/IA_10_nota.md`
- Aprendizajes:
  - Un thin slice debe integrar RAG, guardrails, evals y observabilidad; no es solo un prompt suelto.
- Pendientes:
  - Iniciar Parte II (ML clásico) o construir el thin slice del capstone siguiendo lo anterior.

