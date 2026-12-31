from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from townlight_parks.main import _dispose_workpaper_repository, app
from townlight_parks.persistence import ParksWorkpaperRepository
from townlight_parks.registration import RecreationProgram

client = TestClient(app)
PROGRAM = RecreationProgram("Swim lessons", "youth", "https://parks.example/register", "Ramp access")
STAFF_HEADERS = {
    "X-Townlight-Parks-Staff-Key": "test-only-key",
    "X-Townlight-Parks-Role": "staff",
}


def test_repository_persists_registration_and_maintenance(tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_parks.db"
    repo = ParksWorkpaperRepository(db_url=f"sqlite+pysqlite:///{db_path.as_posix()}")
    reg = repo.create_registration(program=PROGRAM)
    triage = repo.create_maintenance(issue="trash bin full", location="Oak Park")
    repo.engine.dispose()
    reloaded = ParksWorkpaperRepository(db_url=f"sqlite+pysqlite:///{db_path.as_posix()}")
    assert reloaded.get_registration(reg.assistance_id).program_title == "Swim lessons"
    assert reloaded.get_maintenance(triage.triage_id).suggested_category == "park-cleanup"
    reloaded.engine.dispose()
    db_path.unlink()


def test_parks_persistence_api_round_trip(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_parks-api.db"
    monkeypatch.setenv("TOWNLIGHT_PARKS_STAFF_API_KEY", "test-only-key")
    monkeypatch.setenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}")
    _dispose_workpaper_repository()
    reg = client.post(
        "/api/v1/townlight_parks/registration-assistance",
        headers=STAFF_HEADERS,
        json={"program": PROGRAM.__dict__},
    )
    fetched_reg = client.get(
        f"/api/v1/townlight_parks/registration-assistance/{reg.json()['assistance_id']}",
        headers=STAFF_HEADERS,
    )
    triage = client.post(
        "/api/v1/townlight_parks/maintenance-triage",
        headers=STAFF_HEADERS,
        json={"issue": "trash bin full", "location": "Oak Park"},
    )
    fetched_triage = client.get(
        f"/api/v1/townlight_parks/maintenance-triage/{triage.json()['triage_id']}",
        headers=STAFF_HEADERS,
    )
    _dispose_workpaper_repository()
    monkeypatch.delenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL")
    assert fetched_reg.status_code == 200
    assert fetched_reg.json()["staff_review_required"] is True
    assert fetched_triage.status_code == 200
    assert fetched_triage.json()["suggested_category"] == "park-cleanup"
    db_path.unlink()


def test_get_registration_without_persistence_returns_actionable_503(monkeypatch) -> None:
    monkeypatch.setenv("TOWNLIGHT_PARKS_STAFF_API_KEY", "test-only-key")
    monkeypatch.delenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", raising=False)
    _dispose_workpaper_repository()
    response = client.get(
        "/api/v1/townlight_parks/registration-assistance/example",
        headers=STAFF_HEADERS,
    )
    assert response.status_code == 503
    assert "Set TOWNLIGHT_PARKS_WORKPAPER_DB_URL" in response.json()["detail"]["fix"]


def test_get_maintenance_missing_id_returns_actionable_404(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "townlight_parks-missing.db"
    monkeypatch.setenv("TOWNLIGHT_PARKS_STAFF_API_KEY", "test-only-key")
    monkeypatch.setenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}")
    _dispose_workpaper_repository()
    response = client.get(
        "/api/v1/townlight_parks/maintenance-triage/missing",
        headers=STAFF_HEADERS,
    )
    _dispose_workpaper_repository()
    monkeypatch.delenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL")
    assert response.status_code == 404
    assert "POST /api/v1/townlight_parks/maintenance-triage" in response.json()["detail"]["fix"]
    db_path.unlink()


def test_persisted_workpaper_routes_require_staff_key(monkeypatch) -> None:
    monkeypatch.setenv("TOWNLIGHT_PARKS_STAFF_API_KEY", "test-only-key")
    monkeypatch.delenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", raising=False)
    _dispose_workpaper_repository()
    routes = (
        (
            "POST",
            "/api/v1/townlight_parks/registration-assistance",
            {"program": PROGRAM.__dict__},
        ),
        ("GET", "/api/v1/townlight_parks/registration-assistance/example", None),
        (
            "POST",
            "/api/v1/townlight_parks/maintenance-triage",
            {"issue": "trash bin full", "location": "Oak Park"},
        ),
        ("GET", "/api/v1/townlight_parks/maintenance-triage/example", None),
    )
    for method, path, payload in routes:
        missing = client.request(method, path, json=payload)
        assert missing.status_code == 403, (method, path, missing.text)
        assert missing.json()["detail"]["message"] == "Staff role required."
        wrong = client.request(
            method,
            path,
            headers={
                "X-Townlight-Parks-Staff-Key": "wrong-key",
                "X-Townlight-Parks-Role": "staff",
            },
            json=payload,
        )
        assert wrong.status_code == 403, (method, path, wrong.text)
        assert wrong.json()["detail"]["message"] == "Staff API key is missing or invalid."

    saved = client.post(
        "/api/v1/townlight_parks/registration-assistance",
        headers=STAFF_HEADERS,
        json={"program": PROGRAM.__dict__},
    )
    assert saved.status_code == 200, saved.text
    assert saved.json()["assistance_id"] is None
    missing_db = client.get(
        "/api/v1/townlight_parks/maintenance-triage/example",
        headers=STAFF_HEADERS,
    )
    assert missing_db.status_code == 503
    assert "Set TOWNLIGHT_PARKS_WORKPAPER_DB_URL" in missing_db.json()["detail"]["fix"]

    monkeypatch.delenv("TOWNLIGHT_PARKS_STAFF_API_KEY", raising=False)
    unconfigured = client.post(
        "/api/v1/townlight_parks/registration-assistance",
        headers=STAFF_HEADERS,
        json={"program": PROGRAM.__dict__},
    )
    assert unconfigured.status_code == 503
    assert "Staff API key auth is not configured." in unconfigured.text
    assert "TOWNLIGHT_PARKS_STAFF_API_KEY" in unconfigured.text
