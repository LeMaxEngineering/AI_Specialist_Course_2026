# IA.2 — Tokens, embeddings y por qué importan

## Escena para arrancar
Llegas a una guardia nocturna: los clientes reportan “sensor offline” y “dispositivo sin conexión”. El dashboard solo busca coincidencias exactas, así que trata ambos mensajes como distintos incidentes. Resultado: duplican tickets, nadie entiende el volumen real y tú pagas más por cada consulta al LLM porque mandas texto redundante. Con un mapa mental claro de **tokens** y **embeddings** podemos dejar de apagar incendios a ciegas.

## Qué queremos lograr hoy
1. Diferenciar **tokenizar** (cortar texto) de **vectorizar** (convertirlo en números con significado).
2. Entender cómo impacta en **costos** y **latencia** cuando usamos APIs de LLM.
3. Prepararnos para la búsqueda semántica y el RAG del capstone.

## Mini historia (sí pasó)
Un equipo de soporte compartía prompts de 4 000 tokens “por si acaso”. Pagaban 3× el costo necesario porque nadie había explicado que cada palabra extra suma tokens y dólares. Después, quisieron hacer un buscador “inteligente” comparando strings exactos, pero falló miserablemente de todos modos. Solo cuando visualizaron embeddings como puntos en un mapa entendieron que podían agrupar mensajes parecidos aunque no coincidieran las palabras.

## Mapa mental express
| Concepto | ¿Qué es? | ¿Para qué se usa aquí? | Pregunta que debes poder responder |
| --- | --- | --- | --- |
| **Token** | Fragmento de texto (palabra o parte) que el modelo entiende. | Calcular costos, límites de contexto y limpiar prompts. | ¿Cuántos tokens tiene mi prompt y cómo reducirlos sin perder sentido? |
| **Embedding** | Vector numérico que preserva “cercanía semántica”. | Medir similitud entre alertas, buscar evidencia para RAG. | ¿Cómo sé si dos tickets significan lo mismo aunque la frase cambie? |

> **Cercanía semántica** = dos textos transmiten la misma idea aunque sus palabras difieran. “sensor offline” y “dispositivo sin conexión” terminan con embeddings cercanos.

## Ejemplo guiado
1. Frase original: “El sensor está offline, prioricen”.
2. **Tokenización (simplificada)**: `["El", "sensor", "está", "offline", ",", "prioricen"]`.
3. **Embeddings**: cada token (o la frase completa) se convierte en un vector. Imagina “sensor” → `[0.2, -0.7, 1.1, …]` y “dispositivo” → `[0.18, -0.65, 1.05, …]`; están “cerca” porque comparten significado.
4. Para deduplicar tickets, calculamos la similitud entre vectores. Si superan un umbral, se agrupan y dejamos de bombardear al LLM con texto repetido.

## Checklist de entendimiento
- ¿Puedes estimar mentalmente cuántos tokens tiene un correo corto? (Pista: 1 token ≈ 4 caracteres en inglés, un poco menos en español).  
  - *Respuesta ejemplo:* “Un correo de 200 caracteres son ~50 tokens, así calculo el costo antes de enviar el prompt.”
- ¿Sabes explicar con tus palabras cómo un embedding ayuda a buscar “conceptos” y no solo palabras?  
  - *Respuesta ejemplo:* “Los embeddings representan el significado; así encuentro ‘sensor offline’ aunque alguien escriba ‘dispositivo sin conexión’.”
- ¿Puedes dar un ejemplo propio de dos frases distintas que deberían terminar juntas en el mapa?  
  - *Respuesta ejemplo:* “Ticket A dice ‘API timeout’, ticket B ‘servicio no respondió a tiempo’; deberían agruparse porque describen el mismo fallo.”

## Errores comunes
1. **Confundir tokens con caracteres**: no es lo mismo; “lluvia” puede dividirse en más de un token.
2. **Creer que embeddings son solo para IA avanzada**: los usamos desde ya para búsqueda, dedupe y clasificación. Por ejemplo, Google en su buscador los usa desde hace muchos años.
3. **No medir costos**: enviar prompts gigantes “para que no falte info” puede triplicar el gasto mensual.

## Ejercicio (el mismo del libro, resuelto a mano)
> Convence a un colega de que los embeddings son mejores que buscar coincidencias exactas.

Respuesta modelo:
- “Offline” y “sin conexión” no comparten letras, así que una búsqueda literal falla.
- Un embedding traduce ambas frases a vectores cercanos porque el modelo aprendió su relación.
- Si calculo la similitud de esos vectores puedo detectar que hablan del mismo incidente y actuar a tiempo.

## Puente a la próxima lección
IA.3 será sobre **entrenamiento vs inferencia**. Ya sabemos que podemos representar texto como números; ahora veremos qué implica entrenar esos números vs usarlos para predecir.
