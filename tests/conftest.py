"""Configure test isolation for Townlight Parks tests."""

import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("TOWNLIGHT_PARKS_WORKPAPER_DB_URL", None)
os.environ.pop("TOWNLIGHT_PARKS_STAFF_API_KEY", None)
os.environ.pop("TOWNLIGHT_PARKS_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_PARKS_AI_TRAINING_ALLOWED", None)
os.environ.pop("TOWNLIGHT_PARKS_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_PARKS_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["TOWNLIGHT_PARKS_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"townlight-parks-test-{os.getpid()}.json"
)
os.environ["TOWNLIGHT_PARKS_TESTING"] = "1"

import townlight_parks.main as main_module


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    main_module._dispose_workpaper_repository()
    yield
    main_module._dispose_workpaper_repository()
