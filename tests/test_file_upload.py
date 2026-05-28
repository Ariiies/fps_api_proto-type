"""
Tests for file upload validation.
"""
import io
import pytest
from tests.conftest import VALID_HEADERS


def test_unsupported_mime_type_returns_400(client):
    fake_txt = io.BytesIO(b"plain text content")
    response = client.post(
        "/fps-api/process-file",
        headers=VALID_HEADERS,
        files={"file": ("document.txt", fake_txt, "text/plain")},
    )
    assert response.status_code == 400
    assert "not allowed" in response.json()["detail"].lower()


def test_pdf_upload_accepted(client):
    with open("tests/fixtures/sample_invoice.pdf", "rb") as f:
        response = client.post(
            "/fps-api/process-file",
            headers=VALID_HEADERS,
            files={"file": ("invoice.pdf", f, "application/pdf")},
        )
    assert response.status_code == 200


def test_jpeg_upload_accepted(client):
    fake_img = io.BytesIO(b"\xff\xd8\xff" + b"\x00" * 100)  # minimal JPEG header
    response = client.post(
        "/fps-api/process-file",
        headers=VALID_HEADERS,
        files={"file": ("photo.jpg", fake_img, "image/jpeg")},
    )
    assert response.status_code == 200
