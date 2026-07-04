# ParseViz

ParseViz is an interactive LL(1) grammar explorer for compiler-design courses. It accepts a context-free grammar and a tokenized test string, then walks through the full parser-construction pipeline:

1. Grammar validation and symbol discovery
2. Immediate and indirect left-recursion detection
3. Left-recursion elimination
4. Left factoring
5. FIRST and FOLLOW fixed-point computation
6. LL(1) table construction with conflict detection
7. Stack-based parser animation
8. Parse-tree visualization and export

## Quick Start

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.api.main:app --reload --port 8000
```

Run this from the repository root if your shell cannot resolve the `backend` package.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## Grammar Format

```text
E -> E + T | T
T -> T * F | F
F -> ( E ) | id
```

Tokens are separated by spaces. Epsilon can be written as `epsilon`, `eps`, `λ`, or `ε`.

## API

- `GET /health`
- `POST /analyze`
- `POST /export/table.csv`
- `POST /export/table.xlsx`
- `POST /export/sets.csv`
- `POST /export/sets.xlsx`
- `POST /export/tree.json`
- `POST /export/tree.svg`

Example request:

```json
{
  "grammar": "S -> A b\nA -> a | epsilon",
  "test_string": "a b"
}
```

## Testing

```bash
pytest backend/tests
```

Current suite: 12 backend tests covering algorithms, API health, analysis, spreadsheet export, and parse-tree export.

## Docker

```bash
docker compose up --build
```

Frontend: `http://localhost:5173`  
Backend: `http://localhost:8000`

## Demo GIF

Use any screen recorder:

1. Load the `Left Recursion` sample.
2. Click `Analyze`.
3. Move through the parse animation controls.
4. Export the table and parse-tree SVG.
