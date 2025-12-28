# 03 — Roadmap (12 semanas, 8h/semana)

> Ajustable. Esta versión asume que quieres A) ML clásico + B) GenAI en producción.

## Semana 1 — Base de ingeniería
- Repo, estructura, entorno, FastAPI skeleton
- Logging, config, secretos
- Entregable: servicio levantando + endpoint health

## Semana 2 — Telemetría y modelado de datos
- Schema de dispositivos/telemetría/incidentes
- Ingesta + agregación por ventanas
- Entregable: scripts + DB con datos de ejemplo

## Semana 3 — ML baseline (incidentes)
- Features, train/valid split correcto
- Modelo baseline + métricas
- Entregable: pipeline reproducible + reporte

## Semana 4 — Tuning + validación + drift (intro)
- Optuna (o similar) + análisis de errores
- Entregable: mejora medible + notas de decisión

## Semana 5 — LLM fundamentos + prompt suite
- Plantillas, parámetros, tests de prompts
- Entregable: prompts versionados + pruebas

## Semana 6 — Embeddings + Vector DB
- Chunking + metadata
- Entregable: indexador + búsqueda semántica

## Semana 7 — RAG v1 (con citas)
- Retriever + generator + citations
- Entregable: endpoint RAG con evidencia

## Semana 8 — RAG v2 (mejoras)
- Reranking o estrategias multi-query
- Entregable: mejora medible en evals

## Semana 9 — Agente v1 (herramientas)
- Tools: KB search, device summary, ticket create/update
- Entregable: agente que ejecuta una tarea end-to-end

## Semana 10 — Seguridad + guardrails
- Prompt injection, PII, permisos, confirmaciones
- Entregable: políticas + pruebas de ataque

## Semana 11 — Evals + Observabilidad
- Golden set, métricas, trazas
- Entregable: suite de evals + report

## Semana 12 — Deploy local + documentación final
- docker-compose
- README de operación
- Demo script

