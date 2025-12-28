**# IA.1 — El mapa mental de IA, ML, DL y LLM (versión humana)**

## Calentamiento: una escena real
Imagina que acabas de llegar a una reunión con la CTO. En la slide número 2 alguien escribió: “Usemos IA para priorizar tickets y un LLM para responderlos”. La CTO te pregunta: “¿Eso es lo mismo, cierto?”. Si no tienes un mapa mental claro, la reunión se convierte en una conversación confusa y caras en blanco.  
Esta lección es ese mapa mental. La idea es que, al terminarla, puedas explicar con confianza qué pertenece a qué y cuándo usar cada pieza.

### Mini historia (esto pasó)
Hace unos años, una empresa de Telecomunicaciones quiso “implementar IA” para monitorear antenas. Contrataron consultores, pagaron licencias de un motor de reglas y después de seis meses no tenían nada que aprendiera por sí mismo. ¿Por qué? Nunca diferenciaron reglas (IA tradicional) de modelos que aprenden (ML). Cuando llegó la segunda ola (LLMs) tenían tanta confusión interna que los equipos repetían los mismos errores, solo que con nombres más modernos.

## Lectura base y apoyo
- Capítulo completo en `[PATH]/esp/libro.md`, sección **IA.1**.
- Glosario recomendado: `[PATH]/esp/curso/06_glosario_ia.md` (entradas IA, ML, DL, LLM, RAG).

## Desgranando las siglas (con ejemplos que sí importan)

| Sigla (nombre completo)           | ¿Qué es realmente?                                                                 | Imagen mental / ejemplo vivo                                                                 |
| ---                               | ---                                                                                | ---                                                                                           |
| **IA — Inteligencia Artificial**  | Sistemas que simulan decisiones humanas usando reglas, heurísticas o búsqueda.     | Un algoritmo que decide qué ascensor enviar basándose en reglas programadas.                  |
| **ML — Machine Learning**         | Subconjunto de IA que aprende patrones desde datos etiquetados.                    | Un modelo que aprende a clasificar tickets en “crítico / no crítico” a partir del historial.  |
| **DL — Deep Learning**            | Familia de ML con redes neuronales profundas para entender audio, texto, imagen.   | El modelo que convierte voz a texto en tu celular.                                            |
| **LLM — Large Language Model**    | Tipo específico de DL entrenado en gigantescos corpus para predecir el siguiente token y generar texto coherente. | GPT, Claude, Llama respondiendo preguntas o escribiendo código.                              |

Visualízalo como **muñecas rusas**: `LLM ⊂ DL ⊂ ML ⊂ IA`. Cada capa incluye a la anterior, pero no todas las necesidades requieren llegar a la más sofisticada.

## ¿Por qué te debe importar (de verdad)?
1. **Hablar con negocio/CTO sin humo**  
   Cuando te pidan “metamos IA en esto”, puedes preguntar: “¿Necesitamos reglas?, ¿un modelo que aprenda?, ¿o un LLM que genere texto?”.
2. **Decidir bien dónde invertir**  
   Si un problema se resuelve con reglas, no lances un LLM de miles de dólares. Al revés, si necesitas entender texto no estructurado, un motor de reglas se quedará corto.
3. **Capstone y vida real**  
   En el proyecto trabajaremos con ML clásico (triage de severidad) y con LLMs+RAG (para responder con evidencia). Si mezclamos conceptos, terminamos usando un martillo gigante para clavar un alfiler.

> Nota rápida: **RAG** (Retrieval-Augmented Generation) es la técnica de darle evidencia al LLM antes de pedirle una respuesta. Definición completa en el glosario: [`06_glosario_ia.md`](../06_glosario_ia.md#rag).

## Errores comunes que verás (y cómo evitarlos)
1. **“IA = LLM”**  
   No. La mayoría de procesos críticos siguen usando ML tradicional o reglas. Los LLMs son una parte reciente del universo.
2. **Subestimar ML clásico**  
   Gente que salta directo a LLMs sin probar si un árbol de decisión ya resuelve el problema.
3. **Sobreprometer**  
   Sin claridad de términos, prometes “IA autónoma” y luego terminas haciendo dashboards. Este módulo te permite anclar expectativas reales.

## Ejercicio guiado (hazlo, no lo leas)
1. **Describe tu contexto**: elige un problema real de tu empresa (ej. “Saber si un ticket es crítico”).  
2. **Clasifícalo** usando la tabla anterior. ¿Se resuelve con reglas? ¿Necesitas aprendizaje? ¿Texto libre?  
3. **Explica en voz alta** (sí, en voz alta) la diferencia entre un motor de reglas y un clasificador entrenado con datos.  
4. **Escribe 3 frases** que usarías con un stakeholder para evitar confusión. Ejemplo: “Podemos empezar con ML, y más adelante usar LLMs para los resúmenes”.

> Si te atoras, vuelve al glosario y a la tabla. La meta es que puedas explicarlo sin mirar notas.

## Cómo saber si “lo entendiste” (checklist personal)
- ¿Podrías explicar la metáfora de las muñecas rusas sin leer nada?  
  - *Respuesta ejemplo:* “Cada sigla está contenida en la anterior: LLM ⊂ DL ⊂ ML ⊂ IA. Así explico de lo general a lo específico.”
- ¿Sabes cuándo un LLM es overkill?  
  - *Respuesta ejemplo:* “Si una regla o modelo clásico resuelve un problema estructurado, usar un LLM sería más caro y complejo sin beneficio.”
- ¿Tienes al menos un ejemplo real (de tu trabajo) para cada sigla?  
  - *Respuesta ejemplo:* “IA = reglas de escalamiento, ML = clasificador de severidad, DL = speech-to-text interno, LLM = chatbot con RAG.”

## Próximo paso
Ahora que el mapa mental está claro, seguimos con **IA.2 — Tokens y embeddings**. Ahí veremos cómo un LLM convierte texto en números, y por qué eso impacta costos y límites de contexto. Asegúrate de registrar en `07_progreso.md` que IA.1 quedó completado con este nuevo enfoque.
