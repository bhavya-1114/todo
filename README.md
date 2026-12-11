# Daymark To-do

A full-stack to-do app with a React frontend, a Flask JSON API, and PostgreSQL persistence in Docker.

## Project layout

- `frontend/` contains the React app and Vite development server.
- `backend/` contains the Flask API, Dockerfile, and Python dependencies.
- `postgresql/` documents the PostgreSQL container and its persistent volume.
- `tests/` contains API tests.

## Run locally

1. Install the backend dependencies and start Flask:

   ```powershell
   python -m pip install -r backend/requirements.txt
   python -m backend.app
   ```

2. In a separate terminal, install the frontend dependencies and start Vite:

   ```powershell
   cd frontend
   npm install
   npm run dev
   ```

3. Open the frontend URL printed by Vite (normally http://127.0.0.1:5173).

Vite proxies `/api` requests to Flask at `http://127.0.0.1:5000`. To host the frontend and API on different origins, set `VITE_API_URL` to the API origin when building the frontend and set `CORS_ORIGINS` on the backend to a comma-separated list of allowed frontend origins.

## API

- `GET /` describes the available API endpoints.
- `GET /api/tasks` lists tasks.
- `POST /api/tasks` creates a task from `{"title":"..."}`.
- `PATCH /api/tasks/<id>` updates completion from `{"completed":true}`.
- `DELETE /api/tasks/<id>` deletes a task.

Local runs use SQLite by default. Set `DATABASE_URL` to use another database. The Docker Compose backend connects to PostgreSQL using its service name.

## Run with Docker

Build the frontend and backend, pull PostgreSQL from Docker Hub, and start all three containers from the project root:

```powershell
docker compose up --build -d
```

Open http://127.0.0.1:8080. The React app is served by Nginx, which proxies API requests to Flask. Flask is also available directly at http://127.0.0.1:5000. PostgreSQL is available locally at 127.0.0.1:5432. The database data persists in the `postgres_data` Docker volume. Set `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD` to customize its credentials; the defaults are for local development only.

Stop the containers with:

```powershell
docker compose down
```

This keeps database data. Add `-v` to remove it. Set `FRONTEND_PORT` to change the frontend host port.
