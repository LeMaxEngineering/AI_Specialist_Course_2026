"""Corre baselines simples para predicción de severidad y reporta métricas.

Propósito

- Medir rápidamente si estamos “aprendiendo algo” vs soluciones simples.
- Evitar dependencias extra: no usa sklearn.

Uso (desde la raíz del repo `[PATH]`)

- Ejecutar baselines con split por tiempo 80/20:
  - `python capstone/ml/run_baselines.py --data capstone/ml/data/tickets.csv`

Notas

- Split por tiempo: ordena por `created_at`.
- Baseline A: severidad más común en train.
- Baseline B: reglas por keywords en `title + description`.

"""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Tuple


@dataclass(frozen=True)
class Row:
    created_at: datetime
    text: str
    severity: int


def _parse_dt(s: str) -> datetime:
    s = (s or "").strip()
    if not s:
        # Si no hay fecha, ponemos una fecha mínima para que quede al inicio.
        return datetime(1970, 1, 1)

    # `datetime.fromisoformat` soporta `YYYY-MM-DDTHH:MM:SS` y variantes.
    # Si viene con `Z`, lo cambiamos por `+00:00`.
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    return datetime.fromisoformat(s)


def load_rows(csv_path: Path) -> List[Row]:
    rows: List[Row] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        for rec in r:
            created_at = _parse_dt(rec.get("created_at", ""))
            title = (rec.get("title") or "").strip()
            desc = (rec.get("description") or "").strip()
            text = f"{title}\n{desc}".lower()
            severity = int(rec.get("severity") or 0)
            rows.append(Row(created_at=created_at, text=text, severity=severity))

    rows.sort(key=lambda x: x.created_at)
    return rows


def time_split(rows: List[Row], train_ratio: float) -> Tuple[List[Row], List[Row]]:
    if not rows:
        return [], []
    train_ratio = max(0.0, min(1.0, train_ratio))
    cut = int(len(rows) * train_ratio)
    cut = max(1, min(len(rows) - 1, cut))
    return rows[:cut], rows[cut:]


def majority_class(train: List[Row]) -> int:
    c = Counter(r.severity for r in train)
    if not c:
        return 0
    return c.most_common(1)[0][0]


def keyword_baseline(text: str, fallback: int) -> int:
    # Reglas simples (ilustrativas). Se pueden mejorar en ML.5 (error analysis).
    rules: List[Tuple[int, Iterable[str]]] = [
        (3, ["offline", "down", "overheat", "temperature crossed", "fire", "smoke"]),
        (2, ["packet loss", "intermittent", "latency", "degraded", "disconnect"]),
        (1, ["warning", "slow", "battery", "sensor"]),
    ]

    for sev, kws in rules:
        for kw in kws:
            if kw in text:
                return sev

    return fallback


def confusion(y_true: List[int], y_pred: List[int]) -> Dict[Tuple[int, int], int]:
    m: Dict[Tuple[int, int], int] = defaultdict(int)
    for yt, yp in zip(y_true, y_pred):
        m[(yt, yp)] += 1
    return dict(m)


def accuracy(y_true: List[int], y_pred: List[int]) -> float:
    if not y_true:
        return 0.0
    ok = sum(1 for yt, yp in zip(y_true, y_pred) if yt == yp)
    return ok / len(y_true)


def underestimation_rate(y_true: List[int], y_pred: List[int]) -> float:
    if not y_true:
        return 0.0
    under = sum(1 for yt, yp in zip(y_true, y_pred) if yp < yt)
    return under / len(y_true)


def per_class_prf(y_true: List[int], y_pred: List[int]) -> Dict[int, Dict[str, float]]:
    classes = sorted(set(y_true) | set(y_pred))
    out: Dict[int, Dict[str, float]] = {}

    for c in classes:
        tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == c and yp == c)
        fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt != c and yp == c)
        fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == c and yp != c)

        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0

        out[c] = {"precision": prec, "recall": rec, "f1": f1}

    return out


def macro_f1(per_class: Dict[int, Dict[str, float]]) -> float:
    if not per_class:
        return 0.0
    return sum(v["f1"] for v in per_class.values()) / len(per_class)


def _run(name: str, y_true: List[int], y_pred: List[int]) -> None:
    per = per_class_prf(y_true, y_pred)
    rep = {
        "accuracy": accuracy(y_true, y_pred),
        "underestimation_rate": underestimation_rate(y_true, y_pred),
        "macro_f1": macro_f1(per),
        "per_class": per,
        "confusion": {f"{k[0]}->{k[1]}": v for k, v in confusion(y_true, y_pred).items()},
    }

    print(f"\n=== {name} ===")
    print(rep)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="CSV exportado (ej: capstone/ml/data/tickets.csv)")
    parser.add_argument("--train-ratio", type=float, default=0.8)
    args = parser.parse_args()

    rows = load_rows(Path(args.data))
    train, test = time_split(rows, args.train_ratio)

    y_true = [r.severity for r in test]
    maj = majority_class(train)

    y_pred_majority = [maj for _ in test]
    y_pred_keywords = [keyword_baseline(r.text, fallback=maj) for r in test]

    print({"n_total": len(rows), "n_train": len(train), "n_test": len(test), "majority": maj})

    _run("Baseline A (majority)", y_true, y_pred_majority)
    _run("Baseline B (keywords)", y_true, y_pred_keywords)


if __name__ == "__main__":
    main()
