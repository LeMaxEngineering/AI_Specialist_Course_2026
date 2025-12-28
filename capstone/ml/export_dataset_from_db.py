"""Exporta tickets desde la base de datos a un CSV.

Propósito

- Dejar un dataset reproducible para los ejercicios de ML (Parte II).
- No depende de pandas ni sklearn: solo usa lo que ya está en la API (SQLAlchemy, python-dotenv).

Uso (desde la raíz del repo `[PATH]`)

- Exportar a CSV:
  - `python capstone/ml/export_dataset_from_db.py --out capstone/ml/data/tickets.csv`

Prerequisitos

- Tener `DATABASE_URL` configurada.
  - Normalmente se define en `[PATH]/capstone/api/.env`.
- Tener la DB levantada y con tablas + datos.

Qué exporta

- Tabla `tickets`:
  - `id`, `created_at`, `title`, `description`, `device_id`, `severity`

"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from dotenv import load_dotenv


def _setup_imports() -> None:
    # Este script vive en `capstone/ml/` y reusa el código de la API que vive en `capstone/api/`.
    # Para poder hacer `import app...` añadimos esa carpeta al sys.path.
    here = Path(__file__).resolve()
    api_dir = here.parents[1] / "api"
    sys.path.insert(0, str(api_dir))

    # Cargamos el .env de la API explícitamente para no depender del cwd.
    load_dotenv(api_dir / ".env")


def export_csv(out_path: Path) -> int:
    _setup_imports()

    from sqlalchemy import select

    from app.db import get_sessionmaker
    from app.models import TicketORM

    out_path.parent.mkdir(parents=True, exist_ok=True)

    SessionLocal = get_sessionmaker()
    session = SessionLocal()

    try:
        rows = session.execute(select(TicketORM)).scalars().all()

        with out_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(
                f,
                fieldnames=[
                    "ticket_id",
                    "created_at",
                    "title",
                    "description",
                    "device_id",
                    "severity",
                ],
            )
            w.writeheader()

            for t in rows:
                w.writerow(
                    {
                        "ticket_id": t.id,
                        "created_at": t.created_at.isoformat() if t.created_at else "",
                        "title": t.title,
                        "description": t.description,
                        "device_id": t.device_id or "",
                        "severity": int(t.severity),
                    }
                )

        return len(rows)
    finally:
        session.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        required=True,
        help="Ruta de salida del CSV (ej: capstone/ml/data/tickets.csv)",
    )
    args = parser.parse_args()

    out_path = Path(args.out)
    n = export_csv(out_path)
    print({"exported_tickets": n, "out": str(out_path)})


if __name__ == "__main__":
    main()
