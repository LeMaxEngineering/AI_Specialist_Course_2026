# 01 — Capstone (Proyecto Final): IoT Ops Copilot + ITSM

## 1. Qué vas a construir

Vas a construir un sistema completo llamado **IoT Ops Copilot**:

- Recibe **telemetría** (eventos y métricas) de dispositivos IoT.
- Detecta y clasifica **incidentes** (ML clásico) y genera contexto.
- Permite hacer **búsqueda y respuesta** sobre documentación (RAG).
- Incluye un **agente** que ejecuta acciones con herramientas (crear/actualizar tickets, buscar runbooks, proponer diagnóstico, generar reportes).
- Trae una suite de **evaluación automática** (para ML y GenAI) y una base de **observabilidad**.

El objetivo NO es “hacer un demo bonito”; es que el resultado sea **creíble como producción**: trazable, evaluado, desplegable y con controles de seguridad.

---

## 2. Caso de uso (historia)

Imagina una empresa con dispositivos desplegados (sensores, gateways, etc.). Los dispositivos reportan:

- Temperatura, voltaje, RSSI, latencia, pérdidas, eventos de reinicio.
- Logs / errores resumidos.

El equipo de soporte usa ITSM (estilo ServiceNow/Jira) con tickets.

### Flujo principal

1. Entra telemetría anómala.
2. Se genera/actualiza un **incidente**.
3. El sistema:
   - clasifica severidad,
   - sugiere causas probables,
   - recupera runbooks relevantes (RAG),
   - propone pasos de mitigación.
4. Un operador conversa con el copiloto:
   - “¿Qué pasó con el dispositivo X en las últimas 6h?”
   - “Dame hipótesis y evidencia.”
   - “Crea un ticket con el resumen y los links a evidencias.”

---

## 3. Arquitectura (componentes)

### 3.1 Servicios (mínimo viable)

- **API (FastAPI)**
  - Endpoints para telemetría, incidentes, búsqueda RAG, agente.
- **Base relacional (PostgreSQL)**
  - Dispositivos, lecturas/telemetría agregada, incidentes, tickets.
- **Vector DB (Qdrant o similar)**
  - Documentos indexados (runbooks, manuales, KB interna).
- **Worker/Jobs**
  - Ingesta de docs, indexación embeddings, agregaciones.

> Nota: lo construiremos “local-first” con `docker-compose`. Si luego quieres, lo migramos a cloud.

### 3.2 Sub-sistemas

#### A) Telemetría
- Modelado de datos (schema)
- Ingesta (batch o streaming simulado)
- Agregaciones por ventana (ej. 5m/1h)

#### B) ML clásico (detección/clasificación)
- Objetivo típico:
  - `incident_severity` (0-3) o `incident_type` (conectividad, energía, sensor, firmware)
- Entrenamiento con features de series de tiempo agregadas
- Evaluación + baseline

#### C) RAG (Knowledge Base)
- Pipeline: documentos -> chunking -> embeddings -> indexación
- Recuperación con filtros por metadata (tipo de dispositivo, familia, firmware)
- Respuestas con citas y evidencia

#### D) Agente
- Un agente que usa herramientas controladas:
  - `search_kb(query, filters)`
  - `get_device_summary(device_id, window)`
  - `get_incident_context(incident_id)`
  - `create_or_update_ticket(payload)`
  - `add_ticket_comment(ticket_id, comment)`
- Reglas:
  - El agente **no inventa acciones**: sólo puede ejecutar herramientas permitidas.
  - Para acciones “peligrosas” (cerrar ticket, cambiar severidad) pedirá confirmación.

#### E) Evaluación (Evals) + Observabilidad
- ML: métricas y validación adecuada
- GenAI:
  - dataset de preguntas tipo “golden set”
  - evaluación de groundedness/faithfulness
- Observabilidad:
  - logs estructurados
  - trazas por request (request_id)
  - medición de latencia y costo (si aplica)

---

## 4. Qué NO vamos a hacer (para mantener foco)

- No haremos un front-end complejo (opcional: una UI simple en Streamlit).
- No haremos entrenamiento de LLM desde cero.
- No resolveremos todos los problemas de streaming real; simularemos eventos.

---

## 5. Entregables (lo que debe quedar en el repo)

### Entregable 1 — Dataset + Telemetría
- Scripts para generar o cargar telemetría de ejemplo
- Esquema de DB + migraciones

### Entregable 2 — Modelo ML
- Notebook o script de entrenamiento
- Pipeline reproducible
- Reporte de métricas y decisión de modelo

### Entregable 3 — RAG
- Ingesta de documentos
- Indexación en vector DB
- Endpoint de búsqueda + respuesta con citas

### Entregable 4 — Agente
- Definición de herramientas
- Orquestación (workflow/agent)
- Políticas de seguridad (confirmación, allowlists)

### Entregable 5 — Evals + Deploy
- Suite de evals automática
- `docker-compose` para levantar servicios
- README de operación: cómo correr, cómo probar, cómo medir

---

## 6. Criterios de “listo” (Definition of Done)

- El sistema corre con un comando (idealmente `docker-compose up`).
- Se pueden ejecutar:
  - una demo de ingesta de telemetría,
  - creación de incidente,
  - consulta RAG con citas,
  - acción del agente creando/actualizando ticket.
- Hay mediciones mínimas:
  - accuracy/F1 del modelo ML
  - resultado de evals GenAI
  - latencia aproximada y logs
- El agente es seguro:
  - no ejecuta acciones fuera de herramientas,
  - pide confirmación en acciones críticas,
  - maneja prompt injection (ver módulo de seguridad).

---

## 7. Por qué este capstone te prepara para las ofertas

Este proyecto toca exactamente lo que piden:

- **AI Model Development**: entrenas y evalúas un modelo (clásico).
- **Data Preparation**: pipeline, limpieza, agregaciones.
- **Model Evaluation & Tuning**: métricas, validación, tuning.
- **Integration & Deployment**: API + workers + DBs + docker.
- **GenAI in production**: embeddings, RAG, agente, evals.
- **Documentation**: runbook de operación + decisiones.

