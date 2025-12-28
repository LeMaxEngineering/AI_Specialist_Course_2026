"""Generador simple de API Key para el capstone.

Propósito

- Generar una cadena aleatoria segura para usar como `API_KEY` en la API.
- Se usa como herramienta pedagógica para evitar hardcodear claves o inventarlas a mano.

Uso (desde `[PATH]/capstone/api`)

- `python scripts/generate_api_key.py`

Luego copia el resultado en:

- `[PATH]/capstone/api/.env` como `API_KEY=...`

"""

from __future__ import annotations

import secrets


def main() -> None:
    print(secrets.token_urlsafe(32))


if __name__ == "__main__":
    main()
