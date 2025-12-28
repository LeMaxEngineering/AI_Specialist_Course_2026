# 04 — Rúbrica de entregables (cómo evaluamos)

## 1) Reproducibilidad
- El proyecto corre desde cero siguiendo instrucciones.
- No depende de configuraciones ocultas.

## 2) Calidad de datos (telemetría)
- Schema claro.
- Transformaciones explicadas.
- Validaciones mínimas.

## 3) ML clásico
- Baseline razonable.
- Métricas correctas para el problema.
- Evita data leakage.

## 4) GenAI (RAG/Agente)
- Respuestas con evidencia (citas o referencias a chunks).
- Herramientas bien definidas (contratos claros).
- Manejo de fallos: timeouts, no-results, respuestas inseguras.

## 5) Seguridad
- Mitigación de prompt injection (al menos controles básicos).
- Manejo de PII.
- Confirmación para acciones críticas.

## 6) Observabilidad
- Logs útiles.
- Identificadores de request.
- Métricas mínimas (latencia, errores).

## 7) Documentación
- README operativo.
- Decisiones técnicas justificadas.
- Cómo ejecutar demo.

