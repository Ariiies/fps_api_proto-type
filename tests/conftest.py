"""
Pytest fixtures shared across all test modules.
"""
import os
import pytest
from fastapi.testclient import TestClient

# Set required env variables before importing the app
os.environ.setdefault("API_SECRET_KEY", "test-secret-key")
os.environ.setdefault("API_KEY_NAME", "X-API-Key")
os.environ.setdefault("URLS", "http://localhost")

from main import app

VALID_API_KEY = os.environ["API_SECRET_KEY"]
VALID_HEADERS = {os.environ["API_KEY_NAME"]: VALID_API_KEY}
INVALID_HEADERS = {os.environ["API_KEY_NAME"]: "wrong-key"}

SAMPLE_PDF_PATH = os.path.join(os.path.dirname(__file__), "fixtures", "sample_invoice.pdf")
ALL_FIELDS = '["name","lastname","age","city","state","gender","telephone","email","distributor_number","folio","regimen_fiscal","color","segment","model_group"]'


@pytest.fixture(scope="function")
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture(autouse=True)
def reset_rate_limiter():
    """Reset the in-memory rate limiter before each test to avoid 429 side effects."""
    from routers.file_process_router import limiter
    limiter._storage.reset()
    yield
