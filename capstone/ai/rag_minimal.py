"""Mini-RAG (Retrieval-Augmented Generation) mínimo para el curso.

Propósito

- Este script existe para que entiendas, con código simple, el patrón RAG:
  1) leer documentos
  2) partirlos en fragmentos (chunks)
  3) recuperar los fragmentos más relevantes para una pregunta
  4) construir un prompt con EVIDENCIA + PREGUNTA

Qué hace

- Busca archivos `.md` y `.txt` dentro de `--docs-folder` (por defecto `esp/curso`).
- Limpia texto básico y lo divide en chunks.
- Calcula similitud entre la pregunta y cada chunk (bag-of-words + cosine) y toma el top-k.
- Construye un prompt que fuerza:
  - responder usando SOLO evidencia
  - decir "No tengo suficiente evidencia" si no alcanza
  - incluir citas tipo `[source:archivo#chunk]`

Qué NO hace

- No llama a ningún LLM (no hay API keys aquí).
- No genera una respuesta final: solo te deja un prompt listo para pegar en tu modelo.

Uso rápido (desde la raíz del repo `[PATH]`)

- Imprimir el prompt en consola:
  - `python capstone/ai/rag_minimal.py --docs-folder esp/curso --query "¿Qué es el capstone?"`

- Guardar el prompt a archivo (recomendado para evitar wrapping del terminal):
  - `python capstone/ai/rag_minimal.py --docs-folder esp/curso --query "¿Qué es el capstone?" --out-prompt out/prompt.txt`

"""

import argparse
import math
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Tuple


_WORD_RE = re.compile(r"[\wáéíóúñü]+", re.IGNORECASE)


@dataclass(frozen=True)
class Chunk:
    doc_id: str
    chunk_id: int
    text: str


def _iter_doc_paths(folder: Path) -> Iterable[Path]:
    for ext in (".txt", ".md"):
        yield from folder.rglob(f"*{ext}")


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _tokenize(text: str) -> List[str]:
    return [t.lower() for t in _WORD_RE.findall(text)]


def _clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [ln.strip() for ln in text.split("\n")]

    paragraphs: List[str] = []
    buf: List[str] = []
    for ln in lines:
        if ln in ("---", "----", "-----", "------", "-------"):
            continue
        if len(ln) >= 8 and set(ln) <= {"-"}:
            continue
        if len(ln) >= 8 and set(ln) <= {"="}:
            continue

        if not ln:
            if buf:
                paragraphs.append(" ".join(buf))
                buf = []
            continue

        ln = re.sub(r"\s+", " ", ln)
        buf.append(ln)

    if buf:
        paragraphs.append(" ".join(buf))

    return "\n\n".join(paragraphs).strip()


def _chunk_text(text: str, max_chars: int, overlap_chars: int) -> List[str]:
    cleaned = _clean_text(text)
    if not cleaned:
        return []

    if max_chars <= 0:
        return [cleaned]

    overlap_chars = max(0, overlap_chars)
    step = max(1, max_chars - overlap_chars)

    chunks: List[str] = []
    i = 0
    while i < len(cleaned):
        end = min(len(cleaned), i + max_chars)
        if end < len(cleaned):
            cut = cleaned.rfind(" ", i, end)
            if cut > i + 50:
                end = cut

        chunk = cleaned[i:end].strip()
        if chunk:
            chunks.append(chunk)

        i += step

    return chunks


def _tf(tokens: List[str]) -> Dict[str, float]:
    d: Dict[str, float] = {}
    for t in tokens:
        d[t] = d.get(t, 0.0) + 1.0
    return d


def _cosine(a: Dict[str, float], b: Dict[str, float]) -> float:
    if not a or not b:
        return 0.0

    dot = 0.0
    for k, v in a.items():
        if k in b:
            dot += v * b[k]

    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0.0 or nb == 0.0:
        return 0.0

    return dot / (na * nb)


def build_chunks(docs_folder: Path, max_tokens: int, overlap: int, max_docs: int) -> List[Chunk]:
    all_paths = sorted(_iter_doc_paths(docs_folder))
    if max_docs > 0:
        all_paths = all_paths[:max_docs]

    chunks: List[Chunk] = []
    for p in all_paths:
        raw = _read_text(p)
        max_chars = max(200, max_tokens * 6)
        overlap_chars = max(0, overlap * 6)
        parts = _chunk_text(raw, max_chars=max_chars, overlap_chars=overlap_chars)
        doc_id = str(p.relative_to(docs_folder)).replace("\\", "/")
        for idx, part in enumerate(parts):
            chunks.append(Chunk(doc_id=doc_id, chunk_id=idx, text=part))

    return chunks


def retrieve(chunks: List[Chunk], query: str, top_k: int) -> List[Tuple[float, Chunk]]:
    q_tf = _tf(_tokenize(query))

    scored: List[Tuple[float, Chunk]] = []
    for c in chunks:
        c_tf = _tf(_tokenize(c.text))
        score = _cosine(q_tf, c_tf)
        if score > 0.0:
            scored.append((score, c))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]


def build_prompt(question: str, retrieved: List[Tuple[float, Chunk]], max_context_chars: int) -> str:
    context_blocks: List[str] = []
    used = 0

    for score, c in retrieved:
        block = (
            f"[source:{c.doc_id}#{c.chunk_id} score={score:.3f}]\n"
            f"{c.text}\n"
        )
        if used + len(block) > max_context_chars:
            break
        context_blocks.append(block)
        used += len(block)

    context = "\n".join(context_blocks).strip()

    return (
        "Eres un asistente. Responde usando SOLO la evidencia proporcionada. "
        "Si la evidencia no alcanza, di exactamente 'No tengo suficiente evidencia'. "
        "Incluye citas con el formato [source:archivo#chunk].\n\n"
        "EVIDENCIA:\n"
        f"{context}\n\n"
        "PREGUNTA:\n"
        f"{question}\n\n"
        "RESPUESTA:\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--docs-folder", default="esp/curso", help="Carpeta con .md/.txt")
    parser.add_argument("--query", required=True, help="Pregunta")
    parser.add_argument("--top-k", type=int, default=4)
    parser.add_argument("--max-docs", type=int, default=0, help="0=sin límite")
    parser.add_argument("--chunk-tokens", type=int, default=200)
    parser.add_argument("--overlap", type=int, default=40)
    parser.add_argument("--max-context-chars", type=int, default=8000)
    parser.add_argument(
        "--chunk-chars",
        type=int,
        default=0,
        help="0=derivar desde --chunk-tokens (aprox). Si lo setéas, controla el tamaño real del chunk.",
    )
    parser.add_argument(
        "--overlap-chars",
        type=int,
        default=0,
        help="0=derivar desde --overlap (aprox). Si lo setéas, controla el solape real del chunk.",
    )
    parser.add_argument(
        "--out-prompt",
        default="",
        help="Si se setea, escribe el prompt a este archivo (evita wrapping del terminal).",
    )

    args = parser.parse_args()

    docs_folder = Path(args.docs_folder)
    if not docs_folder.exists() or not docs_folder.is_dir():
        raise SystemExit(f"docs-folder no existe o no es carpeta: {docs_folder}")

    chunk_tokens = args.chunk_tokens
    overlap = args.overlap
    if args.chunk_chars and args.chunk_chars > 0:
        chunk_tokens = max(1, args.chunk_chars // 6)
    if args.overlap_chars and args.overlap_chars > 0:
        overlap = max(0, args.overlap_chars // 6)

    chunks = build_chunks(docs_folder=docs_folder, max_tokens=chunk_tokens, overlap=overlap, max_docs=args.max_docs)

    if not chunks:
        raise SystemExit("No se encontraron chunks. Verifica que la carpeta tenga .md/.txt con contenido.")

    retrieved = retrieve(chunks, query=args.query, top_k=args.top_k)

    print("=== RETRIEVED ===")
    if not retrieved:
        print("(sin matches; prueba otra query o usa otra carpeta de docs)")
    for score, c in retrieved:
        preview = c.text[:200].replace("\n", " ")
        print(f"- {score:.3f} source:{c.doc_id}#{c.chunk_id} :: {preview}...")

    print("\n=== PROMPT (pegable en tu LLM) ===\n")
    prompt = build_prompt(args.query, retrieved, max_context_chars=args.max_context_chars)
    if args.out_prompt:
        out_path = Path(args.out_prompt)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(prompt, encoding="utf-8")
        print(f"Prompt escrito en: {out_path}")
    else:
        print(prompt)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
