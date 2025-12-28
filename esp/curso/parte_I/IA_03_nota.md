# IA.3 — Entrenamiento vs inferencia (y dónde te paras tú)

## Escena inicial
Estás en una demo interna. Alguien propone “entrenar nuestro propio GPT para soporte”. El gerente aplaude, pero tú sabes que eso significa millones de dólares, clusters y meses de datos que no tenemos. ¿Qué sí está en la cancha? Entrenar modelos clásicos ligeros y orquestar **inferencias** de LLMs ya entrenados. Este módulo te da el lenguaje para aterrizar la conversación.

## Objetivos de la sesión
1. Reconocer qué implica **entrenar** (tiempo, datos, presupuesto) vs **inferir** (usar lo existente).
2. Aterrizar qué partes del capstone requieren entrenamiento propio y cuáles solo necesitan inferencia bien cuidada.
3. Aprender a explicarlo con ejemplos humanos (sin jerga innecesaria).

## Mini historia
Una startup quiso “entrenar su propio modelo conversacional”. Compraron GPUs, descargaron un dataset y se lanzaron sin pipeline de evaluación. Tres meses después seguían ajustando hiperparámetros y nunca llegaron al MVP. En paralelo, otro equipo montó un RAG sencillo sobre GPT-4, afinó prompts y métricas de inferencia y entregó valor en dos semanas. Moral: no todo amerita entrenamiento, pero toda inferencia necesita ingeniería y monitoreo.

## Tabla para tu mapa mental
| Etapa | ¿Qué se hace? | Recursos necesarios | Ejemplo práctico (capstone) | Señal de que eres responsable |
| --- | --- | --- | --- | --- |
| **Entrenamiento** | Ajustar parámetros del modelo a partir de datos etiquetados. | Dataset grande, cómputo, iteración, experiment tracking. | Entrenar el clasificador de severidad con los tickets históricos. | Diseñas features, validas splits, mides métricas y versionas modelos. |
| **Inferencia** | Usar un modelo ya entrenado para predecir/generar. | Modelo disponible (propio o de terceros), infraestructura para servirlo. | Llamar al clasificador ya entrenado o a un LLM (GPT) con contexto RAG. | Controlas prompts, costos por llamada, latencia, guardrails y logging. |

## Checklist rápido
- ¿Puedes explicar por qué entrenar un LLM completo no está en alcance, pero sí entrenar modelos clásicos?  
  - *Respuesta ejemplo:* “Porque entrenar un LLM requiere datos masivos y GPUs; en nuestro scope entrenamos modelos pequeños y usamos LLMs existentes.”
- ¿Sabes qué métricas revisas durante entrenamiento vs durante inferencia?  
  - *Respuesta ejemplo:* “Entrenamiento: loss, F1, overfitting; inferencia: latencia, costo por request, groundedness, tasa de rechazos.”
- ¿Tienes ejemplos de decisiones que solo dependen de inferencia (sin reentrenar nada)?  
  - *Respuesta ejemplo:* “Responder FAQs con RAG usando GPT existente; solo ajusto prompts y monitoreo, no reentreno el modelo.”

## Errores frecuentes
1. **Subestimar entrenamiento**: creer que basta con “darle datos” una vez. En realidad requiere ciclos de prueba, validación y monitoreo continuo.
2. **Sobreestimar inferencia**: pensar que usar la API de un LLM es plug-and-play. Sin prompts cuidados, observabilidad y evals, el sistema se degrada.
3. **Confundir roles**: pedir a un LLM que aprenda políticas cambiantes cuando bastaba con ML clásico entrenado localmente.

## Ejemplo guiado
1. Cliente nuevo llega con un ticket crítico.
2. **Entrenamiento**: semanas antes, alimentaste al modelo con tickets históricos y lo evaluaste. Eso le dio criterio.
3. **Inferencia**: ahora solo pasas el ticket nuevo por el modelo entrenado y obtienes la severidad en segundos.
4. Si el ticket trae mucho contexto textual, el mismo paso de inferencia puede incluir un LLM con RAG para sugerir respuesta, pero sigues usando un modelo ya entrenado.

## Ejercicio
Describe dos escenarios:
1. Necesitas **solo inferencia**: usa la API de un LLM para responder FAQs internas con RAG. Explica qué controlas (prompt, evidencia, costos) aunque no entrenes nada.
2. Necesitas **entrenamiento + inferencia**: construir un clasificador que detecte escalaciones urgentes a partir de tickets etiquetados. Menciona qué datos, métricas y ciclos de validación necesitas.

## Notas finales
- Usa el glosario (`[PATH]/esp/curso/06_glosario_ia.md`) para revisar “Entrenamiento” e “Inferencia”.
- Todo modelo en producción requiere monitoreo en ambas etapas: durante entrenamiento (para no sobreajustar) y durante inferencia (para detectar drift o costos descontrolados).

## Próximo paso
IA.4 — RAG vs Fine-tuning: decidir cuándo traer evidencia y cuándo especializar un modelo.
