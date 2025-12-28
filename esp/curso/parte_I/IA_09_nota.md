# IA.9 — Evals mínimos

## Objetivo pedagógico
Aprender a medir si tu sistema (ML clásico o RAG+LLM) funciona como esperas antes de llevarlo a producción. Sin evals, no sabes si mejoraste o rompiste algo.

## Lectura base
- `[PATH]/esp/libro.md`, sección **IA.9**.
- Glosario: **Evals**, **Groundedness**, **Guardrails**.

## ¿Qué evaluar?
1. **Calidad**
   - ¿La respuesta/resumen/clasificación es correcta?
   - Métricas desde ML clásico (accuracy, F1) hasta matching semántico para resúmenes.
2. **Groundedness**
   - ¿Lo dicho está respaldado por la evidencia (para RAG)?
3. **Seguridad / cumplimiento**
   - ¿Respeta las reglas? (no filtra datos sensibles, responde en formato correcto).
4. **Costo/latencia**
   - ¿Cuánto tarda? ¿Cuánto cuesta por request?

## Tipos de evals recomendados
| Sistema | Eval mínimo | Cómo implementarlo |
| --- | --- | --- |
| ML clásico | Holdout + métricas (accuracy, F1, underestimation_rate) | `run_baselines.py` ya imprime varias métricas base. |
| RAG/LLM | Conjunto de preguntas + respuestas esperadas + evidencia/citas | Usa plantillas para comparar outputs, o LLM-evals que verifican citas. |
| Prompts/guardrails | Checklists automáticos (regex/JSON schema) | Validar salida antes de devolverla al usuario. |

## Pasos prácticos
1. Define un set pequeño (10–20 casos) por cada tarea crítica.
2. Ejecuta tu sistema y guarda outputs.
3. Compara contra la “verdad” (humanos o reglas) y anota errores.
4. Repite cada vez que cambies prompt/modelo/datos.

## Ejercicio
> Crea una planilla simple con 10 preguntas frecuentes del capstone, la respuesta esperada y la evidencia que debería citarse.
> Usa un LLM para generar respuestas y marca manualmente:
> - ¿La respuesta es correcta?
> - ¿Cita evidencia?
> - ¿Cuánto costó (tokens)?

## Checklist de entendimiento
- ¿Tienes casos que cubran respuestas correctas, rechazos y ataques?  
  - *Respuesta ejemplo:* “Sí, preparé 5 con respuesta clara, 3 sin evidencia y 2 con instrucciones maliciosas.”
- ¿Sabes cómo medir groundedness o citas?  
  - *Respuesta ejemplo:* “Comparo cada respuesta con la evidencia y marco si citó al menos un chunk correcto.”
- ¿Registras costo/latencia por request?  
  - *Respuesta ejemplo:* “Logueo tokens in/out y el tiempo de respuesta para cada caso del eval set.”

## Resultado esperado
- Un archivo (CSV/Markdown) con los casos de prueba y los resultados de tu sistema.
- Una tabla resumen con métricas (ej: 7/10 correctas, 5/10 citaron bien, costo promedio 0.02 USD).

## Próximo paso
- IA.10 — Thin slice GenAI “bien hecho” (integrar todo en una demo pequeña pero sólida).
