"""Seed de datos de demo para la API del capstone.

Propósito

- Crear un set pequeño de tickets y comentarios para que puedas probar la API sin tener que
  crearlos a mano.
- Este script es útil para demos, ejercicios del curso y validación rápida de persistencia.

Prerequisitos

- Tener `DATABASE_URL` configurada (por ejemplo vía `.env`).
- Tener migraciones aplicadas (tablas creadas): `alembic upgrade head`.

Uso (desde `[PATH]/capstone/api`)

- Seed idempotente (no duplica si ya existen):
  - `python scripts/seed.py`

- Resetear primero (borra tickets/comentarios) y luego sembrar:
  - `python scripts/seed.py --reset`

Qué NO hace

- No levanta la base de datos.
- No corre migraciones automáticamente.

"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone

from dotenv import load_dotenv
from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.db import get_sessionmaker
from app.models import TicketCommentORM, TicketORM


def _now() -> datetime:
    return datetime.now(timezone.utc)


TICKETS = [
    {
        "id": "11111111-1111-1111-1111-111111111111",
        "title": "Device offline",
        "description": "The device stopped reporting telemetry.",
        "severity": 2,
        "status": "open",
        "device_id": "device_123",
    },
    {
        "id": "22222222-2222-2222-2222-222222222222",
        "title": "High temperature alert",
        "description": "Temperature crossed the configured threshold.",
        "severity": 3,
        "status": "in_progress",
        "device_id": "device_987",
    },
    {
        "id": "33333333-3333-3333-3333-333333333333",
        "title": "Intermittent connectivity",
        "description": "Device experiences periodic packet loss.",
        "severity": 1,
        "status": "resolved",
        "device_id": "device_456",
    },
]

COMMENTS = [
    {
        "id": "aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa",
        "ticket_id": "11111111-1111-1111-1111-111111111111",
        "author": "ops",
        "message": "Investigating connectivity and power state.",
    },
    {
        "id": "bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb",
        "ticket_id": "22222222-2222-2222-2222-222222222222",
        "author": "system",
        "message": "Auto-triage: possible cooling failure.",
    },
    {
        "id": "cccccccc-cccc-cccc-cccc-cccccccccccc",
        "ticket_id": "22222222-2222-2222-2222-222222222222",
        "author": "ops",
        "message": "Dispatching technician to site.",
    },
]


def _reset(session: Session) -> None:
    session.execute(delete(TicketCommentORM))
    session.execute(delete(TicketORM))


def seed(reset: bool) -> dict:
    SessionLocal = get_sessionmaker()
    session = SessionLocal()
    now = _now()

    try:
        if reset:
            _reset(session)

        created_tickets = 0
        created_comments = 0

        for t in TICKETS:
            existing = session.get(TicketORM, t["id"])
            if existing is not None:
                continue

            obj = TicketORM(
                id=t["id"],
                created_at=now,
                updated_at=now,
                title=t["title"],
                description=t["description"],
                severity=t["severity"],
                status=t["status"],
                device_id=t["device_id"],
            )
            session.add(obj)
            created_tickets += 1

        for c in COMMENTS:
            existing = session.get(TicketCommentORM, c["id"])
            if existing is not None:
                continue

            obj = TicketCommentORM(
                id=c["id"],
                ticket_id=c["ticket_id"],
                created_at=now,
                author=c["author"],
                message=c["message"],
            )
            session.add(obj)
            created_comments += 1

        session.commit()
        return {"created_tickets": created_tickets, "created_comments": created_comments}
    finally:
        session.close()


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser()
    parser.add_argument("--reset", action="store_true")
    args = parser.parse_args()

    result = seed(reset=args.reset)
    print(result)


if __name__ == "__main__":
    main()
