# IA.5 — Ejercicios integradores (Parte I)

## Escena de arranque
Terminaste IA.1–IA.4 y sientes que entiendes los conceptos, pero cuando llega un caso real vuelven las dudas: “¿Uso ML clásico, un LLM, o ambos con RAG?”. Esta sesión es un taller guiado para tomar decisiones conscientes antes de tocar código.

## Objetivo pedagógico
Aplicar lo aprendido a situaciones reales del capstone (o de tu día a día) para decidir con criterio entre ML clásico, LLM puro o LLM + RAG, y dejar por escrito la justificación.

## Actividades (con guía narrativa)
1. **Clasifica problemas reales** en tres columnas:
   - ML clásico basta.
   - LLM sin RAG (prompting/inferencia).
   - LLM + RAG (requiere evidencia).
   > Piensa en tickets reales: ¿tienes etiquetas históricas? ¿necesitas citar fuentes?
2. **Justifica cada decisión** respondiendo:
   - ¿Qué datos o knowledge necesitas?
   - ¿Esa información cambia con frecuencia?
   - ¿Qué pasa si eliges la técnica equivocada (riesgo de negocio/técnico)?
3. **Diseña un baseline de formato para LLM**:
   - Elige una tarea (ej. resumen ejecutivo de tickets).
   - Escribe una plantilla o few-shot que garantice formato y tono consistentes.

## Ejemplo resuelto
| Problema real | Técnica | Por qué |
| --- | --- | --- |
| Priorizar tickets por severidad | ML clásico | Etiquetas disponibles (`severity`), decisiones rápidas, explainability sencilla. |
| Responder dudas sobre políticas de acceso | LLM + RAG | La política cambia y debemos citar la versión vigente para evitar errores. |
| Resumir tickets en tono ejecutivo | LLM con prompt estructurado | Datos ya están en el ticket; necesitamos consistencia de estilo/formato. |

## Resultado esperado
- Documento corto (puede ser esta misma nota extendida) con tu tabla y justificación.
- Plantilla/few-shot guardado en el repo para reutilizarlo luego.

## Checklist de autoevaluación
- ¿Al menos un ejemplo en cada categoría (ML, LLM, LLM+RAG)?  
  - *Respuesta ejemplo:* “Sí: severidad = ML, resumen = LLM, políticas = LLM+RAG.”
- ¿Justificaste cada decisión con riesgo y datos disponibles?  
  - *Respuesta ejemplo:* “Indiqué qué datos existen y qué pasa si me equivoco (costos o errores de compliance).”
- ¿Tienes un prompt base listo para IA.6?  
  - *Respuesta ejemplo:* “Ya guardé una plantilla con rol, formato JSON y regla ‘si falta evidencia, dilo’.”

## Próximo paso
IA.6 — convertir prompts improvisados en interfaces diseñadas, con estructura y pruebas.
