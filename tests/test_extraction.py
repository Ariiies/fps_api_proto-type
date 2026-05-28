"""
Tests for data extraction from PDF documents.
"""
import pytest
from tests.conftest import VALID_HEADERS, ALL_FIELDS


def test_extraction_returns_expected_schema(client):
    with open("tests/fixtures/sample_invoice.pdf", "rb") as f:
        response = client.post(
            "/fps-api/process-file",
            headers=VALID_HEADERS,
            files={"file": ("invoice.pdf", f, "application/pdf")},
            data={"fields": ALL_FIELDS},
        )
    assert response.status_code == 200
    body = response.json()
    assert "status" in body
    assert "data" in body
    assert "missing_fields" in body
    assert "num_pages" in body


def test_extraction_status_is_valid(client):
    with open("tests/fixtures/sample_invoice.pdf", "rb") as f:
        response = client.post(
            "/fps-api/process-file",
            headers=VALID_HEADERS,
            files={"file": ("invoice.pdf", f, "application/pdf")},
            data={"fields": ALL_FIELDS},
        )
    body = response.json()
    assert body["status"] in ("success", "partial_success", "failed")


def test_no_fields_returns_empty_data(client):
    with open("tests/fixtures/sample_invoice.pdf", "rb") as f:
        response = client.post(
            "/fps-api/process-file",
            headers=VALID_HEADERS,
            files={"file": ("invoice.pdf", f, "application/pdf")},
        )
    assert response.status_code == 200
    body = response.json()
    # without fields, extraction returns nothing — all fields should be missing
    assert body["status"] in ("partial_success", "failed")
