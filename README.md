# Daymark To-do

A full-stack to-do app with a React frontend, a Flask JSON API, and SQLite persistence.

## Project layout

- `frontend/` contains the React app and Vite development server.
- `app.py` provides the Flask API.
- `instance/todo.db` stores tasks locally.

## Run locally

1. Install the backend dependencies and start Flask:

   ```powershell
   python -m pip install -r requirements.txt
   python app.py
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

The SQLite database is created automatically at `instance/todo.db`.

## Run with Docker

Build and start both containers from the project root:

```powershell
docker compose up --build -d
```

Open http://127.0.0.1:8080. The React app is served by Nginx, which proxies API requests to Flask. Flask is also available directly at http://127.0.0.1:5000. Use the IPv4 address instead of `localhost` if it resolves to IPv6 on your system. The existing `instance/todo.db` is mounted into the backend container so task data persists.

Stop the containers with:

```powershell
docker compose down
```

Set `FRONTEND_PORT` to change the frontend host port.
