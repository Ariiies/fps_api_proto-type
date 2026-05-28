"""
Tests for API key authentication.
"""
import io
import pytest
from tests.conftest import VALID_HEADERS, INVALID_HEADERS


def test_missing_api_key_returns_401(client):
    response = client.post("/fps-api/process-file")
    assert response.status_code == 401


def test_invalid_api_key_returns_403(client):
    with open("tests/fixtures/sample_invoice.pdf", "rb") as f:
        response = client.post(
            "/fps-api/process-file",
            headers=INVALID_HEADERS,
            files={"file": ("invoice.pdf", f, "application/pdf")},
        )
    assert response.status_code == 403


def test_valid_api_key_passes_auth(client):
    with open("tests/fixtures/sample_invoice.pdf", "rb") as f:
        response = client.post(
            "/fps-api/process-file",
            headers=VALID_HEADERS,
            files={"file": ("invoice.pdf", f, "application/pdf")},
        )
    # Auth passed — may be 200 or any non-401/403 status
    assert response.status_code not in (401, 403)
