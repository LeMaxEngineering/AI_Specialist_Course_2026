# IA.6 — Prompting como ingeniería

## Escena inicial
Un analista te comparte un prompt: “Analiza el ticket y dime qué hacer”. Lo pega en el LLM, obtiene algo decente y quiere llevarlo a producción tal cual. Tú ya viste este capítulo: un prompt improvisado es como un endpoint sin contrato. Hoy lo convertimos en una pieza de ingeniería que se versiona, prueba y documenta.

## Objetivos
1. Diseñar prompts con componentes claros (rol, contexto, formato, restricciones, ejemplos).
2. Tratar cada prompt como código: versionado, pruebas, métricas de costo/calidad.
3. Salir con una plantilla lista para usar en el capstone.

## Mini historia
Un equipo lanzó un copiloto interno sin definir formato ni regla de “sin evidencia”. Durante la demo, el LLM inventó un “plan de contingencia” que no existía. Nadie sabía si la culpa era del modelo o del prompt porque no había versiones ni casos de prueba. Luego, adoptaron un proceso: cada prompt vive en un archivo, tiene componentes claros y un conjunto de evals. Desde entonces, cada cambio se prueba como si fuera un release de código.

## Componentes esenciales
1. **Rol / objetivo**: “Eres un analista de soporte…”.
2. **Instrucciones paso a paso**: qué debe hacer (y qué no) el modelo.
3. **Contexto / evidencia**: tickets, metadata, chunks de RAG (sección separada).
4. **Formato esperado**: JSON, tabla, párrafos con citas, etc.
5. **Ejemplos (few-shot)** o “antes/después”.
6. **Restricciones**: qué decir si falta info, cómo manejar confidencialidad.

## Proceso recomendado
1. Define el objetivo y métricas de éxito (qué significa “buen” output).
2. Escribe el prompt con los 6 componentes y guárdalo en `/prompts/`.
3. Crea un set pequeño de pruebas (incluye casos límite y sin evidencia).
4. Itera: cambia una cosa a la vez, mide costo vs calidad, versiona.

## Ejemplo guiado
```
[ROL]
Eres un analista de soporte que resume tickets IoT para ejecutivos.

[INSTRUCCIONES]
1. Lee el ticket y la telemetría proporcionada.
2. Identifica severidad (0-3) y motivo principal.
3. Resume en 3 bullets y propone próximos pasos.
4. Si falta información clave, dilo explícitamente.

[FORMATO]
{
  "severity": 0|1|2|3,
  "summary": "…",
  "next_steps": ["…", "…"],
  "missing_data": ["campo_A", "campo_B"]
}

[EVIDENCIA]
{{ticket_text}}
{{telemetry}}

[REGLAS]
- Si no hay evidencia suficiente, responde "missing_data" con los campos faltantes.
- No inventes datos fuera de la evidencia.

[EJEMPLO]
Input: ...
Output: ...
```

## Ejercicio
Usa uno de tus casos de IA.5 y construye el prompt completo:
- Añade al menos un few-shot.
- Define criterios de validación (JSON schema, campos obligatorios).
- Guarda la versión como `prompts/<nombre>.md` y anota en el progreso cómo lo probaste.

## Checklist de salida
- ¿El prompt deja claro qué hacer si falta evidencia?  
  - *Respuesta ejemplo:* “Incluí una regla explícita: ‘si falta info, responde con missing_data’.”
- ¿Está separado el bloque de contexto/evidencia del bloque de instrucciones?  
  - *Respuesta ejemplo:* “Tengo secciones `[INSTRUCCIONES]` y `[EVIDENCIA]` independientes para evitar prompt injection.”
- ¿Tienes casos de prueba para evitar regresiones?  
  - *Respuesta ejemplo:* “Creé 5 casos (2 normales, 1 sin evidencia, 1 hostil, 1 edge) y los ejecuto antes de cambiar el prompt.”

## Próximo paso
IA.7 — montar el pipeline RAG end-to-end para alimentar esos prompts con evidencia real.
