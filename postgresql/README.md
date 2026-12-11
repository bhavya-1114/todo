# PostgreSQL

The Compose stack pulls the official `postgres:17-alpine` image from Docker Hub.
Database files are persisted in the `postgres_data` named volume. Compose creates
the database and user from `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD`.

The Flask backend creates the application tables when it starts. To discard the
database and its data, run `docker compose down -v` from the project root.