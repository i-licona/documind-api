# DocuMind API

API backend for DocuMind project.

## Description
Service for managing users, customers, documents and extracted document data (INE, CURP, Acta de Nacimiento, CSF).

## Requirements
- Python 3.10+
- PostgreSQL (as configured in the project)

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open interactive docs at: http://localhost:8000/docs

## API spec
Generated OpenAPI spec: `openapi.yaml` (root of the project).

## Tests

```bash
pytest
```

## Notes
- Temporary uploads are stored under `tmp/uploads` (ignored in `.gitignore`).
- MinIO client configuration is in `app/infrastructure/storage`.
