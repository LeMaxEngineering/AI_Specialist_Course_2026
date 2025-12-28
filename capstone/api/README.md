# Capstone API (FastAPI)

Esta carpeta contiene la API del capstone.

## Nota importante (carpeta correcta)

Todos los comandos de instalación y ejecución de esta API deben correrse desde:

- `[PATH]/capstone/api`

Si corres `pip install -r requirements.txt` desde `[PATH]/capstone`, fallará porque ese `requirements.txt` **no existe** ahí.

## Convención de rutas

- **`[PATH]`** significa la carpeta raíz del repositorio.

## Qué incluye

- `GET /health` para verificación.
- ITSM simulado **persistente (PostgreSQL)**:
  - Tickets: crear, listar, leer, actualizar.
  - Comentarios: agregar comentarios a un ticket.

## Endpoints (resumen)

- `GET /health`
- `GET /health/db`
- `GET /metrics`
- `POST /tickets`
- `GET /tickets`
- `GET /tickets/{ticket_id}`
- `PATCH /tickets/{ticket_id}`
- `POST /tickets/{ticket_id}/comments`
- `GET /tickets/{ticket_id}/comments/paged`

## Listar tickets con filtros/paginación

`GET /tickets` soporta parámetros opcionales (si no envías nada, funciona como antes):

- `status`: `open | in_progress | resolved | closed`
- `device_id`: filtra por device
- `severity`: `0..3`
- `limit`: `1..500` (default: `100`)
- `offset`: `>= 0` (default: `0`)
- `sort`: `created_at | updated_at | severity` (default: `created_at`)
- `direction`: `asc | desc` (default: `desc`)

Ejemplos:

- `GET /tickets?limit=10&offset=0`
- `GET /tickets?status=open&sort=severity&direction=desc`
- `GET /tickets?device_id=device_123`

### Paginación con metadata: `GET /tickets/paged`

Si necesitas `total` para UI (paginación real), usa:

- `GET /tickets/paged?limit=10&offset=0`

Respuesta (shape):

- `{ "items": [...], "total": 123, "limit": 10, "offset": 0 }`

### Paginación de comentarios: `GET /tickets/{ticket_id}/comments/paged`

- `GET /tickets/<TICKET_ID>/comments/paged?limit=10&offset=0`

Respuesta (shape):

- `{ "items": [...], "total": 3, "limit": 10, "offset": 0 }`

## Ejecutar (Windows / PowerShell)

0. Variables de entorno (PostgreSQL)

   Esta API requiere `DATABASE_URL`.

   1) Copia:

   - De: `[PATH]/capstone/api/.env.example`
   - A: `[PATH]/capstone/api/.env`

   2) Asegúrate de que PostgreSQL esté levantado (ver `[PATH]/capstone/README.md`).

1. Crear y activar entorno virtual:

   - `python -m venv .venv`
   - `.\.venv\Scripts\Activate.ps1`

   Si PowerShell bloquea la activación (ExecutionPolicy), puedes:

   - Abrir PowerShell como Admin y ejecutar:
     - `Set-ExecutionPolicy RemoteSigned`

   O bien evitar activar el venv y ejecutar siempre con el ejecutable directo:

   - `.\.venv\Scripts\python -m pip install -r requirements.txt`
   - `.\.venv\Scripts\python -m uvicorn app.main:app --reload --port 8000`

2. Instalar dependencias:

   - `pip install -r requirements.txt`

3. Ejecutar migraciones (una vez por máquina/base):

   - `alembic upgrade head`

4. Levantar el servidor:

   - `uvicorn app.main:app --reload --port 8000`

## Ejecutar con Docker Compose (recomendado)

Desde `[PATH]/capstone`:

1) Levanta todo:

- `docker compose up -d --build`

2) Crea tablas (migración):

- `docker compose run --rm api alembic upgrade head`

3) Abre:

- `http://localhost:8000/docs`

## Probar rápido

- Health:
  - `http://localhost:8000/health`

- Health DB (readiness):
  - `http://localhost:8000/health/db`

- Docs (Swagger):
  - `http://localhost:8000/docs`

- Métricas (texto):
  - `http://localhost:8000/metrics`

Nota: para evitar alta cardinalidad, las métricas agrupan requests 404 sin ruta conocida bajo `path="__not_found__"`.

## Observabilidad mínima (Request ID)

La API agrega un header en cada respuesta:

- `X-Request-ID`: útil para correlacionar requests en logs.

Puedes enviar tu propio `X-Request-ID` (si no, la API genera uno).

## Errores consistentes (shape único)

La API devuelve errores con un JSON consistente e incluye `request_id` para correlación.

Shape:

- `{ "error": { "type": "...", "message": "...", "details": ... }, "request_id": "..." }`

Además, las respuestas de error también incluyen el header:

- `X-Request-ID`

## Rate limiting (básico)

La API aplica un rate limit simple (en memoria) por IP.

Excepciones (no aplica rate limit):

- `/health`
- `/health/db`
- `/metrics`
- `/docs`
- `/openapi.json`

Configuración por variables de entorno:

- `RATE_LIMIT_WINDOW_SECONDS` (default: `60`)
- `RATE_LIMIT_MAX_REQUESTS` (default: `120`)

Cuando se excede el límite:

- Status: `429`
- Error `type`: `rate_limited`

## API Key (opcional)

Si defines `API_KEY` en tu `.env`, la API exigirá el header:

- `X-API-Key: <API_KEY>`

Se aplica a:

- Todos los endpoints de escritura (`POST`, `PATCH`, etc.)
- `GET /metrics`

Para generar una clave:

- `python scripts/generate_api_key.py`

## Verificar persistencia (prueba rápida)

1. Crea un ticket (Swagger o curl).
2. Detén el servidor (Ctrl+C) y vuelve a levantarlo.
3. Lista tickets (GET `/tickets`).

Si el ticket sigue ahí, la persistencia en PostgreSQL está funcionando.

## Probar con curl (opcional)

Crear ticket:

- `curl -X POST http://localhost:8000/tickets -H "Content-Type: application/json" -d "{\"title\":\"Device offline\",\"description\":\"The device stopped reporting telemetry\",\"severity\":2,\"device_id\":\"device_123\"}"`

Listar tickets:

- `curl http://localhost:8000/tickets`

Actualizar ticket (ejemplo: cambiar status a in_progress):

- `curl -X PATCH http://localhost:8000/tickets/<TICKET_ID> -H "Content-Type: application/json" -d "{\"status\":\"in_progress\"}"`

Agregar comentario:

- `curl -X POST http://localhost:8000/tickets/<TICKET_ID>/comments -H "Content-Type: application/json" -d "{\"author\":\"ops\",\"message\":\"Investigating connectivity\"}"`

## Seed de datos (demo)

Para poblar PostgreSQL con tickets/comentarios de ejemplo:

1) Asegúrate de tener:

- PostgreSQL levantado
- Migraciones aplicadas: `alembic upgrade head`

2) Ejecuta el seed desde `[PATH]/capstone/api`:

- `python scripts/seed.py`

Si quieres borrar primero la data existente y volver a crear el set demo:

- `python scripts/seed.py --reset`

3) Verifica en la API:

- `GET /tickets`

