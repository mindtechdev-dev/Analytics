# Mindtech Analytics – Plataforma Financiera Auditable

Esqueleto inicial del proyecto: backend (FastAPI) + base de datos (PostgreSQL/TimescaleDB) + caché (Redis), orquestados con Docker Compose.

## Requisitos

- Docker Desktop instalado y corriendo.

## Cómo levantar el proyecto

1. Clona el repositorio y entra a la carpeta:
   ```bash
   git clone <URL_DEL_REPO>
   cd mindtech-platform
   ```

2. Copia el archivo de variables de entorno de ejemplo:
   ```bash
   cp backend/.env.example backend/.env
   ```
   (En Windows PowerShell: `copy backend\.env.example backend\.env`)

3. Levanta todo el sistema:
   ```bash
   docker compose up --build
   ```

4. Verifica que está funcionando:
   - API: http://localhost:8000
   - Documentación interactiva (Swagger): http://localhost:8000/docs
   - Estado del servicio: http://localhost:8000/health
   - Estado de la base de datos: http://localhost:8000/health/db

5. Para apagar todo:
   ```bash
   docker compose down
   ```
   (agrega `-v` al final si además quieres borrar los datos de la base de datos)

## Estructura del proyecto

```
mindtech-platform/
├── docker-compose.yml       # Orquesta backend + db + redis
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── .env.example
│   └── app/
│       ├── main.py          # Punto de entrada de FastAPI
│       ├── core/config.py   # Configuración (variables de entorno)
│       ├── db/session.py    # Conexión a la base de datos
│       ├── models/          # Modelos de datos (SQLAlchemy)
│       ├── schemas/         # Esquemas de validación (Pydantic)
│       └── api/routes/      # Endpoints de la API
```

## Estado actual

Esto es un esqueleto inicial (Fase 1 del roadmap: definición y diseño). Ya incluye:

- [x] Backend FastAPI corriendo en Docker
- [x] Base de datos TimescaleDB (PostgreSQL + extensión de series temporales) corriendo en Docker
- [x] Redis disponible para colas/caché futuras
- [x] Modelo inicial de `usuarios`
- [x] Endpoints de salud (`/health`, `/health/db`)

Próximos pasos según el roadmap interno: autenticación (JWT + MFA), modelo completo de roles/permisos (RBAC), y capa de auditoría inmutable.
