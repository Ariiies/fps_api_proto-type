# FPS API — File Processing Service

> FastAPI prototype for structured data extraction from PDF/image documents.

Designed with production-oriented patterns (API key auth, rate limiting, modular architecture, typed schemas) and presented as a functional prototype ready for further development.

---

## Table of Contents

- [Description](#description)
- [Architecture](#architecture)
- [Request flow](#request-flow)
- [Tech stack](#tech-stack)
- [Environment variables](#environment-variables)
- [Running locally](#running-locally)
- [Quick smoke test](#quick-smoke-test)
- [Endpoints](#endpoints)
- [Example request & response](#example-request--response)
- [Known limitations & possible improvements](#known-limitations--possible-improvements)

---

## Description

FPS API is a microservice that receives a PDF (or image) file via HTTP, extracts text using [`pdfplumber`](https://github.com/jsvine/pdfplumber), and applies configurable regex patterns to return structured fields (name, email, folio, city, etc.).

Originally designed for a document-processing pipeline, it was preserved as a portfolio prototype demonstrating clean API design in Python/FastAPI.

---

## Architecture

```
fps_api_proto-type/
├── main.py                  # App entry point: FastAPI setup, CORS, rate limiting
├── core/
│   ├── config.py            # Settings loaded from .env
│   ├── security.py          # API key validation dependency
│   └── decorators/
│       └── text.py          # @ensure_clean_text decorator
├── routers/
│   └── file_process_router.py  # POST /fps-api/process-file endpoint
├── services/
│   ├── manage_file_service.py  # Orchestrates file reading and extraction
│   └── extract_data_service.py # Applies regex patterns to extracted text
├── schemas/
│   ├── schemas.py           # Pydantic API models: InvoiceData, FileProcessedResponse
│   └── schemas_internal.py  # Internal dataclass DTOs used between service layers
├── utils/
│   ├── patterns.py          # Regex patterns dictionary (field → pattern)
│   └── text_tools.py        # Text normalization helper
└── tests/
    ├── conftest.py           # Fixtures: TestClient, API key, rate limit reset
    ├── test_auth.py          # Auth: 401 / 403 / valid key scenarios
    ├── test_file_upload.py   # MIME type validation
    └── test_extraction.py    # End-to-end extraction flow
```

---

## Request flow

```
Client
  │
  ▼
POST /fps-api/process-file
  │  (multipart: file + fields JSON string)
  │
  ├─ Rate limiter check (5 req/min per IP)
  ├─ API key validation (X-API-Key header)
  ├─ MIME type validation (PDF, JPG, PNG)
  │
  ▼
manage_file_service.process_file()
  │  pdfplumber extracts raw text
  │
  ▼
extract_data_service.extract_data()
  │  @ensure_clean_text normalizes whitespace
  │  regex patterns applied per requested field
  │
  ▼
FileProcessedResponse
  {status, message, num_pages, data, missing_fields}
```

---

## Tech stack

| Component | Library |
|---|---|
| API framework | [FastAPI](https://fastapi.tiangolo.com/) |
| ASGI server | [Uvicorn](https://www.uvicorn.org/) |
| PDF extraction | [pdfplumber](https://github.com/jsvine/pdfplumber) |
| Data validation | [Pydantic v2](https://docs.pydantic.dev/) |
| Rate limiting | [slowapi](https://github.com/laurentS/slowapi) |
| Environment config | [python-dotenv](https://github.com/theskumar/python-dotenv) |
| Testing | [pytest](https://pytest.org/) + [httpx](https://www.python-httpx.org/) |

---

## Environment variables

Copy `.env.example` to `.env` and fill in the values:

```bash
cp .env.example .env
```

| Variable | Description | Example |
|---|---|---|
| `API_KEY_NAME` | Header name for the API key | `X-API-Key` |
| `API_SECRET_KEY` | Secret key value clients must send | `your-secret-here` |
| `URLS` | Comma-separated allowed CORS origins | `http://localhost:3000` |

---

## Running locally

```bash
# 1. Clone the repo
git clone https://github.com/your-username/fps-api.git
cd fps-api

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and set API_SECRET_KEY

# 5. Run the server
python main.py
# API available at http://localhost:8001
# Swagger docs at http://localhost:8001/docs
```

### Run tests

```bash
pytest tests/ -v
```

## Quick smoke test

Use bundled files in `test_docs/` to run a quick manual validation.

```bash
curl -X POST http://localhost:8001/fps-api/process-file \
  -H "X-API-Key: your-secret-here" \
  -F "file=@test_docs/invoice_1.pdf;type=application/pdf" \
  -F 'fields=["name","lastname","age","city","state","gender","telephone","email","distributor_number","folio","regimen_fiscal","color","segment","model_group"]'
```

You can repeat the same request with `test_docs/invoice_2.pdf` to compare extraction behavior across sample documents.

---

## Endpoints

| Method | Path | Description | Auth required |
|---|---|---|---|
| `POST` | `/fps-api/process-file` | Upload a file and extract structured data | ✅ API Key |

---

## Example request & response

```bash
curl -X POST http://localhost:8001/fps-api/process-file \
  -H "X-API-Key: your-secret-here" \
  -F "file=@invoice.pdf;type=application/pdf" \
  -F 'fields=["name","email","folio","city","telephone"]'
```

**Response `200 OK`:**

```json
{
  "status": "partial_success",
  "message": "Found 3 fields. Missing 2. Source: local_extraction",
  "num_pages": 1,
  "data": {
    "name": "Aries",
    "email": "aries@test.mx",
    "folio": "67890",
    "city": null,
    "telephone": null
  },
  "missing_fields": ["city", "telephone"]
}
```

**Possible `status` values:**

| Value | Meaning |
|---|---|
| `success` | All requested fields were found |
| `partial_success` | Some fields found, some missing |
| `failed` | No fields could be extracted |

---

## Known limitations & possible improvements

### Current limitations

- Regex patterns are designed for **Spanish-language** documents with specific label formats (e.g. `Nombre:`, `Ciudad:`). Different layouts will likely miss fields.
- Image files (JPG/PNG) are accepted by the MIME validator but **OCR is not implemented** — only PDF text extraction is active.
- Fields are matched by exact label presence; multi-line or table-formatted PDFs may not be handled correctly.

### Possible improvements

- Add OCR support for images via `pytesseract` or a cloud vision API.
- Introduce configurable extraction strategies (regex, NLP, LLM) as injectable backends.
- Replace in-memory rate limiting with a Redis backend for horizontal scalability.
- Add field confidence scores to the response.
- Support multi-document batch processing.

---

## Notes

This project is a **functional prototype**. The architecture intentionally mirrors production patterns (layered services, dependency injection, typed schemas, environment-based config) to demonstrate design decisions, not just code that runs.
