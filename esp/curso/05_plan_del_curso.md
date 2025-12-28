# Plan del curso — Especialista en IA (propósito y estructura)

## Propósito de este documento

Este archivo define el **plan de estudio** del curso (qué aprender, en qué orden y con qué entregables) para que puedas avanzar con foco en **IA/ML/LLMs**.

- La guía “tipo libro” con el paso a paso vive en: `[PATH]/esp/libro.md`.
- El material complementario por capítulos vive en: `[PATH]/esp/curso/`.

Este documento sirve como:

- mapa de navegación (qué viene después)
- contrato de entregables (qué significa “avanzar”)
- guía de ritmo (8–12 semanas recomendado, adaptable)

---

# Estructura del curso (4 partes)
-------------------------------
Parte I — Fundamentos de IA (mental models + criterio técnico)
Objetivo: entender qué es “IA” en la práctica y cómo razonar sobre modelos/sistemas.
Qué vas a dominar
  IA vs ML vs DL vs LLM
  tokens, embeddings, contexto
  entrenamiento vs inferencia
  RAG vs fine‑tuning (cuándo y por qué)
  primeros principios: qué puede fallar y cómo medirlo
  Entregables
  3 ejercicios cortos por lección (como los que ya dejé en el libro)
  checklist de decisión (RAG vs FT, LLM vs ML clásico, etc.)

Parte II — ML clásico práctico (lo que sigue siendo “rey” en producción)
Objetivo: saber construir y evaluar modelos supervisados de forma seria.
Qué vas a dominar
  features + leakage
  train/val/test correcto
  métricas (precision/recall, ROC-AUC, calibration)
  drift y monitoreo
  baseline fuerte + “model iterativo”
  Entregable
  mini‑proyecto: un clasificador/score (ej. severidad/prioridad de incidentes) con evaluación y reporte

Parte III — LLM Engineering en producción (lo que hoy se paga)
Objetivo: construir apps confiables con LLMs.
Qué vas a dominar
  prompting como ingeniería (formatos, constraints, JSON)
  RAG de punta a punta (chunking, retrieval, citas/evidencia)
  agentes + herramientas (tool calling)
  guardrails (prompt injection, data exfiltration, policies)
  evaluación de LLMs (evals): exactitud, groundedness, seguridad, costo/latencia
  Entregables
  RAG funcional con evidencia/citas
  suite mínima de evals automatizables (aunque sea simple al inicio)

Parte IV — Capstone end‑to‑end (sistema real)
Objetivo: unir todo y que quede demostrable.
Qué vas a construir
  ML clásico para clasificación/scoring de incidentes
  base de conocimiento + embeddings + RAG
  agente que usa herramientas (tickets, notas, reportes)
  observabilidad (logs/metrics/tracing básico), hardening mínimo
  Entregable
  demo reproducible + rúbrica de entregables