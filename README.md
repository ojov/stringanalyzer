# String Analyzer Service

FastAPI implementation of the String Analyzer service required for Backend Wizards — Stage 1.

## Quick features
- Analyze strings and compute: length, palindrome (case-insensitive), unique characters, word count, sha256 hash, character frequency map.
- Store results in a SQLite database (file: `data.db`).
- CRUD endpoints: create, read, list (with filtering), natural-language filter endpoint, delete.
- Tests included (pytest + httpx).

## Requirements
- Python 3.10+ (3.11 recommended)

## Install

```bash
python -m venv .venv
source .venv/bin/activate    # macOS / Linux
.venv\Scripts\activate     # Windows (PowerShell)
pip install -r requirements.txt

# create database (optional - the app will create it on first run)
python main.py --init-db

# run with uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Endpoints
POST /strings — Create / analyze string

GET /strings/{string_value} — Get specific string

GET /strings — List all strings with query filters

GET /strings/filter-by-natural-language?query=... — Natural language filtering (simple heuristics)

DELETE /strings/{string_value} — Delete string

See main.py for exact input/output shapes.