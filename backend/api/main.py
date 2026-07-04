from __future__ import annotations

import json

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

from backend.algorithms.pipeline import analyze
from backend.exports.spreadsheet import EXCEL_MEDIA_TYPE, sets_csv, sets_xlsx, table_csv, table_xlsx
from backend.exports.tree import tree_svg
from backend.grammar.reader import GrammarSyntaxError
from backend.models.schemas import AnalyzeRequest


app = FastAPI(title="ParseViz API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/analyze")
def analyze_endpoint(payload: AnalyzeRequest) -> dict:
    try:
        return {"result": analyze(payload.grammar, payload.test_string)}
    except GrammarSyntaxError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/export/table.csv")
def export_table_csv(payload: AnalyzeRequest) -> Response:
    result = analyze(payload.grammar, payload.test_string)
    return Response(table_csv(result["table"]), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=parse-table.csv"})


@app.post("/export/table.xlsx")
def export_table_xlsx(payload: AnalyzeRequest) -> Response:
    result = analyze(payload.grammar, payload.test_string)
    return Response(
        table_xlsx(result["table"]),
        media_type=EXCEL_MEDIA_TYPE,
        headers={"Content-Disposition": "attachment; filename=parse-table.xlsx"},
    )


@app.post("/export/sets.csv")
def export_sets_csv(payload: AnalyzeRequest) -> Response:
    result = analyze(payload.grammar, payload.test_string)
    return Response(
        sets_csv(result["first"], result["follow"]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=first-follow.csv"},
    )


@app.post("/export/sets.xlsx")
def export_sets_xlsx(payload: AnalyzeRequest) -> Response:
    result = analyze(payload.grammar, payload.test_string)
    return Response(
        sets_xlsx(result["first"], result["follow"]),
        media_type=EXCEL_MEDIA_TYPE,
        headers={"Content-Disposition": "attachment; filename=first-follow.xlsx"},
    )


@app.post("/export/tree.json")
def export_tree_json(payload: AnalyzeRequest) -> Response:
    result = analyze(payload.grammar, payload.test_string)
    return Response(
        json.dumps(result["parse"]["tree"], indent=2),
        media_type="application/json",
        headers={"Content-Disposition": "attachment; filename=parse-tree.json"},
    )


@app.post("/export/tree.svg")
def export_tree_svg(payload: AnalyzeRequest) -> Response:
    result = analyze(payload.grammar, payload.test_string)
    return Response(
        tree_svg(result["parse"]["tree"]),
        media_type="image/svg+xml",
        headers={"Content-Disposition": "attachment; filename=parse-tree.svg"},
    )
