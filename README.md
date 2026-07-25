# Runbook Gallery

An API-driven runbook execution engine for managing and running operational procedures. Store, organize, and execute runbooks through a RESTful API—perfect for incident response, routine maintenance, and automated operational procedures.

## Features

- **CRUD Operations** — Create, read, update, delete runbooks
- **Execution Engine** — Execute runbooks with parameters and audit logging
- **Health Checks** — Endpoint monitoring and service status
- **FastAPI** — Modern async Python framework with auto-generated docs
- **SQLite Database** — Lightweight persistent storage
- **Docker Ready** — Docker and docker-compose included
- **CORS Enabled** — Cross-origin requests supported

## Quick Start

### Using Docker Compose

```bash
make build    # Build the Docker image
make up       # Start the service
make logs     # View logs
make down     # Stop the service
```

The API will be available at `http://localhost:8000`.

### Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env

# Start the server
python -m uvicorn app.main:app --reload
```

## API Endpoints

### Health
- `GET /` — Health check

### Runbooks
- `GET /runbooks` — List all runbooks
- `GET /runbooks/{name}` — Get a specific runbook
- `POST /runbooks` — Create a new runbook
- `PUT /runbooks/{name}` — Update a runbook
- `DELETE /runbooks/{name}` — Delete a runbook

### Execution
- `POST /runbooks/{name}/execute` — Execute a runbook with parameters

## Example: Create and Execute a Runbook

### 1. Create a Runbook

```bash
curl -X POST http://localhost:8000/runbooks \
  -H "Content-Type: application/json" \
  -d '{
    "name": "restart-database",
    "description": "Restart the production database service",
    "steps": [
      {"step": 1, "action": "systemctl stop postgres"},
      {"step": 2, "action": "sleep 5"},
      {"step": 3, "action": "systemctl start postgres"}
    ]
  }'
```

### 2. Execute the Runbook

```bash
curl -X POST http://localhost:8000/runbooks/restart-database/execute \
  -H "Content-Type: application/json" \
  -d '{
    "parameters": {}
  }'
```

## Configuration

See `.env.example` for available settings:

- `DATABASE_URL` — SQLite database path
- `CORS_ORIGINS` — Allowed origins for CORS
- `LOG_LEVEL` — Logging verbosity

## Architecture

- **app/main.py** — FastAPI application setup
- **app/routers/** — API endpoint handlers
- **app/services/** — Business logic and runbook execution
- **app/models/** — SQLAlchemy database models
- **app/schemas/** — Pydantic request/response schemas
- **config/** — Environment configuration

## Development

```bash
# Run tests
make test

# Format code
make format

# Lint
make lint
```

## Use Cases

- **Incident Response** — Store and quickly execute IR procedures
- **Routine Maintenance** — Schedule and execute maintenance tasks
- **On-call Procedures** — Standardize operational workflows
- **Audit Trail** — Track who executed what and when

## Status

- **Version:** 1.0.0
- **Status:** Ready for development
- **Next Steps:** Implement runbook templates, add scheduling support, integrate with alerting systems

## License

MIT — Use freely, modify as needed.

---

**To get started:** Clone the repo, run `make up`, then POST your first runbook to `/runbooks` and execute it.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for first concrete runbook implementation, scheduling, and audit workflow.

---
