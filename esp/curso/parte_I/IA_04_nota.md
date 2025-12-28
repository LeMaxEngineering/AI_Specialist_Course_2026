# IA.4 — RAG vs Fine-tuning (regla práctica de decisión)

## Escena para situarnos
Soporte lanza una nueva política de créditos. El equipo de producto pide “ajustar el LLM” para que la recite al pie de la letra, pero esa política cambia cada trimestre. ¿Resuelves reentrenando el modelo? No. Lo sensato es traer la versión vigente cada vez (**RAG**) y solo considerar un ajuste del modelo (**fine-tuning**) si necesitas estilo o clasificaciones muy específicas y estables. Esta sesión es tu brújula.

## Objetivos de la sesión
1. Diferenciar cuándo usar RAG, cuándo fine-tuning y cuándo combinarlos.
2. Entender impacto en mantenimiento: actualizar documentos vs reentrenar modelos.
3. Aprender a explicárselo a negocio sin tecnicismos innecesarios.

## Mini historia
Una empresa bancaría fine-tuneó GPT-3.5 con 200 FAQs internas para que hablara como su marca. Al mes, la mitad de las políticas cambió y el modelo seguía citando reglas viejas. Terminaron reentrenando varias veces sin lograr cobertura completa. La solución real fue montar RAG para traer siempre la política vigente y mantener un pequeño fine-tuning solo para tono/estructura. Aprendieron que RAG no es un parche: es la forma de inyectar facts frescos.

## Tabla de decisión rápida
| Necesidad principal | ¿Qué eliges? | ¿Por qué? |
| --- | --- | --- |
| La verdad está en documentos que cambian (KB interna, releases, tickets) | **RAG** | Recuperas evidencia cada vez, citas fuentes y manejas cambios editando documentos, no modelos. |
| Quieres que el modelo hable/etiquete con un estilo fijo y repetible | **Fine-tuning** | Aprendes el tono, formato o clasificación a partir de ejemplos propios. No dependes de documentos externos. |
| Necesitas hechos actualizados + tono muy específico | **RAG + fine-tuning** | RAG aporta facts frescos; el fine-tuning moldea cómo se expresan. |

## Checklist antes de decidir
- ¿Tus políticas o KB cambian frecuente? → favorece RAG.  
  - *Respuesta ejemplo:* “Sí, actualizamos la política cada trimestre; prefiero RAG para no reentrenar.”
- ¿Buscas consistencia en formato (ej. siempre 3 bullets y un score)? → considera fine-tuning.  
  - *Respuesta ejemplo:* “Necesito siempre 3 bullets y un score JSON, así que un fine-tuning ligero o prompt estructurado me garantiza el formato.”
- ¿Puedes mantener la infraestructura para reentrenar cada vez que cambie algo? Si no, evita depender solo de fine-tuning.  
  - *Respuesta ejemplo:* “No tengo GPUs ni presupuesto para reentrenar seguido; RAG es más sostenible.”
- ¿Tienes ejemplos etiquetados de buena calidad? Sin ellos, fine-tuning fallará.  
  - *Respuesta ejemplo:* “Solo tengo 10 ejemplos bien curados; antes de fine-tuning necesito recopilar más o me quedo con prompting.”

## Ejercicio (resumen)
> Lista 2 tareas reales y decide RAG vs fine-tuning, justificando la respuesta.

### Resolución ejemplo
1. **Responder preguntas sobre políticas internas que cambian cada mes** → RAG (la evidencia se actualiza rápido).
2. **Generar reportes en JSON con un formato exacto** → fine-tuning o structured prompts para fijar el formato.

## Dudas / notas
- Muchas veces se combinan: RAG para obtener contexto + un modelo fine-tuned para formato.

## Próximo paso
- IA.5 — ejercicios integradores para reforzar lo visto.
