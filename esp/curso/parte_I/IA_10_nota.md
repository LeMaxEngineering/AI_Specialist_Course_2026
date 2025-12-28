# IA.10 — Thin slice GenAI “bien hecho”

## Objetivo pedagógico
Construir una demostración pequeña pero completa que integre todo lo aprendido (prompts, RAG, evals, guardrails) para mostrar valor rápido sin sacrificar calidad.

## ¿Qué es un “thin slice”?
- Una versión mínima de la solución final que ya entrega valor.
- No es un prototipo desechable: debe ser demostrable y medible.
- Incluye desde ingestión → RAG/prompt → validación → logging.

## Componentes mínimos
1. **Entrada clara** (ej: pregunta del analista + ticket). 
2. **Pipeline RAG** (chunking + retrieval + prompt estructurado).
3. **Guardrails** (sin evidencia → “no sé”, JSON schema, filtros sensibles).
4. **Evals rápidos** (casos de prueba antes de mostrarlo a stakeholders).
5. **Observabilidad** (logs, IDs de evidencia, costo aproximado por request).

## Pasos para construirlo
1. Selecciona un caso de uso: “resumen ejecutivo del ticket + próximos pasos”.
2. Define un prompt robusto (IA.6) + pipeline RAG (IA.7) + defensas (IA.8).
3. Ejecuta evals mínimos (IA.9) con 10 casos: guarda outputs y métricas.
4. Prepara una demo reproducible (script/notebook + README con instrucciones).
5. Anota TODO en el progreso para que sea verificable.

## Ejemplo de entregable
- Script o notebook `thin_slice_genai.py` que:
  - recibe un ticket + KB
  - construye el prompt
  - genera respuesta con citas y reglas anti-injection
  - valida contra un JSON schema
  - loguea costo y latencia
- README indicando cómo correrlo y qué evals usar antes/después.

## Criterios de “bien hecho”
- Responde en <5s para la mayoría de los casos (local o API).
- 0 alucinaciones en 10 casos de prueba (o dice “no sé” cuando aplica).
- Incluye citas y guarda la evidencia usada.

## Checklist final
- ¿Tu thin slice cubre entrada, retrieval, prompt, guardrails, evals y observabilidad?  
  - *Respuesta ejemplo:* “Sí: script recibe ticket, hace RAG, genera respuesta con citas, valida JSON y loguea costo/latencia.”
- ¿Documentaste cómo correrlo y qué evals ejecutar antes de mostrarlo?  
  - *Respuesta ejemplo:* “Incluí un README con comandos y una lista de 10 casos para validar antes de cada demo.”
- ¿Tienes una política clara de ‘sin evidencia’ y métricas de calidad?  
  - *Respuesta ejemplo:* “El prompt exige `no_evidencia` y reporto % de respuestas con citas + tiempo promedio.”

## Próximo paso
- Con esto cierras Parte I (fundamentos). A partir de aquí seguimos con Parte II (ML clásico) o construimos el thin slice real en el capstone.
