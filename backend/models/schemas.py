from __future__ import annotations

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    grammar: str = Field(min_length=1)
    test_string: str = ""


class AnalyzeResponse(BaseModel):
    result: dict
