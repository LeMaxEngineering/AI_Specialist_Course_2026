# IA.7 — RAG desde cero

## Objetivo pedagógico
Entender y practicar el pipeline completo de **Retrieval-Augmented Generation**: desde preparar documentos hasta inyectar evidencia en el prompt. Esto es la base del capstone y de cualquier sistema que combine conocimiento propio + LLMs.

## Lectura base
- `[PATH]/esp/libro.md`, sección **IA.7**.
- Glosario: **RAG**, **Retrieval**, **Chunk**, **Embedding**, **Vector DB**.

## Pipeline paso a paso
1. **Fuente de documentos**
   - Markdown, PDFs, tickets, KB interna.
2. **Chunking**
   - Divide en fragmentos manejables (ej. 500–1000 tokens) con solape.
3. **Embeddings**
   - Convierte cada chunk a un vector (usa un modelo de embeddings).
4. **Indexación (Vector DB)**
   - Guarda embeddings + metadata (ID, fuente, timestamp) en Qdrant u otro.
5. **Consulta (Retrieval)**
   - Para cada pregunta, calcula la similitud y trae el top-k de chunks relevantes.
6. **Construir el prompt**
   - Instrucciones claras + evidencia con IDs/citas.
7. **Generación**
   - El LLM responde usando solo la evidencia. Si no basta, debe decirlo.
8. **Citas / auditoría**
   - Incluye referencia al chunk/archivo para verificar.

## Ejemplo mínimo (resumen)
- Script `capstone/ai/rag_minimal.py` demuestra el flujo completo sin dependencias externas.
- Ejecuta: `python capstone/ai/rag_minimal.py --docs-folder esp/curso --query "¿Qué es el capstone?"`
- Observa cómo construye el prompt con `[source:archivo#chunk]`.

## Ejercicio
> Toma un conjunto pequeño de documentos (3–5). Corre el script de ejemplo o arma un cuaderno rápido que:
> 1. Lea los docs.
> 2. Cree embeddings (aunque sea con un vectorizador simple).
> 3. Busque los top-3 fragmentos y arme un prompt con evidencia.
> 4. Describe dónde pondrías este pipeline en tu arquitectura (batch vs on-demand).

## Notas prácticas
- Monitorea distribución de embeddings y cobertura de chunks.
- Registra qué versión del índice estás usando (control de cambios).
- Define políticas de “sin evidencia suficiente” para evitar alucinaciones.

## Checklist de entendimiento
- ¿Puedes explicar dónde se corta el flujo si no hay evidencia suficiente?  
  - *Respuesta ejemplo:* “En el paso de retrieval/prompt exijo que, si top-k viene vacío, el modelo responda ‘No tengo suficiente evidencia’.”
- ¿Sabes qué metadata guardas en el índice para auditoría?  
  - *Respuesta ejemplo:* “Almaceno `source`, `chunk_id` y `timestamp` para rastrear qué documento alimentó la respuesta.”
- ¿Tienes un plan para versionar el índice cuando cambien los documentos?  
  - *Respuesta ejemplo:* “Cada rebuild incrementa `index_version` y lo registro en los logs junto al request.”

## Próximo paso
- IA.8 — Prompt Injection (cómo defender el pipeline RAG).
