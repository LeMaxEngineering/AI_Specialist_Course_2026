# Capstone — Infraestructura local (Docker)

Este directorio contiene la infraestructura local para el capstone **IoT Ops Copilot + ITSM**.

## Convención de rutas

- **`[PATH]`** significa la carpeta raíz del repositorio.

## Servicios

- **PostgreSQL** (relacional): almacena dispositivos, telemetría agregada, incidentes y tickets simulados.
- **Qdrant** (vector DB): almacena embeddings y chunks de la base de conocimiento.
- **API (FastAPI)**: expone endpoints ITSM (tickets/comentarios) y observabilidad.

## Paso a paso (rápido)

0. Verifica Docker:

   - `docker --version`
   - `docker compose version`

1. Copia el archivo de variables de entorno:

   - De: `[PATH]/capstone/.env.example`
   - A: `[PATH]/capstone/.env`

2. Levanta los servicios:

   - Ejecuta desde `[PATH]/capstone`:

     - `docker compose up -d`

3. Ejecuta migraciones de la API (una vez por base):

   - `docker compose run --rm api alembic upgrade head`

4. Abre:

   - API docs: `http://localhost:8000/docs`
   - API metrics: `http://localhost:8000/metrics`

## Troubleshooting

### Error: `docker : El término 'docker' no se reconoce...`

Significa que **Windows no encuentra el comando `docker`**. Las causas más comunes son:

1. Docker Desktop no está instalado.
2. Docker Desktop está instalado, pero no está ejecutándose.
3. Docker está instalado, pero tu terminal no tiene el `PATH` actualizado (reinicio de terminal).

Pasos recomendados:

1. Instala Docker Desktop (Windows) y reinicia la sesión si te lo pide.
2. Abre Docker Desktop y espera a que indique que está listo.
3. Cierra y vuelve a abrir la terminal.
4. Verifica con:
   - `docker --version`

Si sigues sin tener `docker`, revisa:

- Si existe el ejecutable en una ruta típica como:
  - `C:\Program Files\Docker\Docker\resources\bin\docker.exe`

3. Verifica que estén vivos:

- PostgreSQL (healthcheck):
  - `docker ps` (deberías ver `ai_specialist_postgres` como healthy tras unos segundos)

- Qdrant (HTTP):
  - Abre en el navegador: `http://localhost:6333/dashboard`
  - O prueba: `curl http://localhost:6333/healthz`

## Apagar

- `docker compose down`

## Notas

- Si el puerto 5432 o 6333 está ocupado, cambia `POSTGRES_PORT` o `QDRANT_HTTP_PORT` en `[PATH]/capstone/.env`.
