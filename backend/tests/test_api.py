from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


GRAMMAR = "E -> T X\nX -> + T X | epsilon\nT -> id"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_analyze_endpoint():
    response = client.post("/analyze", json={"grammar": GRAMMAR, "test_string": "id + id"})
    assert response.status_code == 200
    payload = response.json()["result"]
    assert payload["parse"]["accepted"] is True


def test_sets_csv_export():
    response = client.post("/export/sets.csv", json={"grammar": GRAMMAR, "test_string": "id"})
    assert response.status_code == 200
    assert "FIRST" in response.text
    assert "FOLLOW" in response.text


def test_table_xlsx_export():
    response = client.post("/export/table.xlsx", json={"grammar": GRAMMAR, "test_string": "id"})
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/vnd.openxmlformats-officedocument")
    assert response.content[:2] == b"PK"


def test_tree_exports():
    payload = {"grammar": GRAMMAR, "test_string": "id"}
    json_response = client.post("/export/tree.json", json=payload)
    svg_response = client.post("/export/tree.svg", json=payload)
    assert json_response.status_code == 200
    assert json_response.json()["label"] == "E"
    assert svg_response.status_code == 200
    assert "<svg" in svg_response.text
