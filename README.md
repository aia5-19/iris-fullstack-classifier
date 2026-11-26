# Iris Full-Stack Classifier

A full-stack Iris species classifier, runnable with a single command:

- **API** (`api/`): FastAPI service serving a trained scikit-learn model (`POST /predict`) and logging every inference to PostgreSQL.
- **UI** (`ui/`): Streamlit app with a floral theme where you enter sepal/petal measurements (cm) and see the predicted species.
- **Database**: `postgres:16-alpine` with a persistent volume (`pgdata`).

Classes: setosa (0), versicolor (1), virginica (2).

## Run

```bash
docker compose up --build
```

| Service | URL |
|---|---|
| UI (Streamlit) | http://localhost:8501 |
| API docs (Swagger) | http://localhost:8000/docs |

Inside Compose the UI reaches the API at `http://api:8000` (service name, not `localhost`).

## Verify the database logging

After making a prediction in the UI:

```bash
docker compose exec db psql -U postgres -d iris -c "select * from inferences;"
```

## Configuration

`api/.env` holds the connection string used by the API; it matches the PostgreSQL settings in `compose.yaml`:

```
DATABASE_URL=postgresql://postgres:postgres@db:5432/iris
```

## UI theme

The UI uses a flower-photo background. Two themes are included: `blossom` (default, pink flowers on warm yellow) and `daisies`. To switch, add `UI_THEME: daisies` under `ui` -> `environment` in `compose.yaml` and rebuild.

## Stop

```bash
docker compose down        # keep data
docker compose down -v     # also delete the database volume
```

See `api/README.md` for API details.
