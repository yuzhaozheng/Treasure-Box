from fastapi.testclient import TestClient

from treasure_box.api.app import app


def test_healthz() -> None:
    response = TestClient(app).get("/healthz")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_session_uses_tenant_scope() -> None:
    app.state.runtimes = {}
    response = TestClient(app).post("/v1/sessions", json={"tenant_id": "tenant-a"})
    assert response.status_code == 200
    assert response.json()["session_id"].startswith("session-")