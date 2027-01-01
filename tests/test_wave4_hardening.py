from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError, OperationalError

from townlight_parks import main as parks_main


@pytest.mark.parametrize("blank", ["", "   ", "\t\n"])
def test_blank_workpaper_db_url_treated_as_unconfigured(
    monkeypatch: pytest.MonkeyPatch, blank: str
) -> None:
    monkeypatch.setenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", blank)
    assert parks_main._workpaper_database_url() is None


def test_workpaper_db_url_strips_whitespace(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", "  sqlite:///./parks.db  ")
    assert parks_main._workpaper_database_url() == "sqlite:///./parks.db"


def test_integrity_and_sqlalchemy_errors_map_to_409_and_503(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("TOWNLIGHT_PARKS_STAFF_API_KEY", "test-staff-key")
    monkeypatch.setenv("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", "sqlite:///:memory:")
    headers = {
        "X-Townlight-Parks-Role": "staff",
        "X-Townlight-Parks-Staff-Key": "test-staff-key",
    }

    class _ConflictRepo:
        def get_registration(self, _id: str) -> None:
            raise IntegrityError("INSERT", {}, Exception("dup"))

    class _DownRepo:
        def get_registration(self, _id: str) -> None:
            raise OperationalError("SELECT", {}, Exception("down"))

    client = TestClient(parks_main.app, raise_server_exceptions=False)
    monkeypatch.setattr(parks_main, "_get_workpaper_repository", lambda: _ConflictRepo())
    r409 = client.get("/api/v1/townlight_parks/registration-assistance/r-1", headers=headers)
    assert r409.status_code == 409

    monkeypatch.setattr(parks_main, "_get_workpaper_repository", lambda: _DownRepo())
    r503 = client.get("/api/v1/townlight_parks/registration-assistance/r-1", headers=headers)
    assert r503.status_code == 503
