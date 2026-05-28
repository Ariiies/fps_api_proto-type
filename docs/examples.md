# FPS API — Usage Examples

Base URL: `http://localhost:8001`

All requests require the `X-API-Key` header.

---

## POST /fps-api/process-file

### Extract all available fields from a PDF

```bash
curl -X POST http://localhost:8001/fps-api/process-file \
  -H "X-API-Key: your-secret-here" \
  -F "file=@invoice.pdf;type=application/pdf" \
  -F 'fields=["name","lastname","age","city","state","gender","telephone","email","distributor_number","folio","regimen_fiscal","color","segment","model_group"]'
```

### Extract only specific fields

```bash
curl -X POST http://localhost:8001/fps-api/process-file \
  -H "X-API-Key: your-secret-here" \
  -F "file=@invoice.pdf;type=application/pdf" \
  -F 'fields=["name","email","folio"]'
```

### Upload without specifying fields (returns empty extraction)

```bash
curl -X POST http://localhost:8001/fps-api/process-file \
  -H "X-API-Key: your-secret-here" \
  -F "file=@invoice.pdf;type=application/pdf"
```

---

## Expected responses

### Success (all fields found)

```json
{
  "status": "success",
  "message": "Found 14 fields. Missing 0. Source: local_extraction",
  "num_pages": 1,
  "data": {
    "name": "Aries",
    "lastname": "Nameless",
    "age": "30",
    "city": "La Paz",
    "state": "Baja California Sur",
    "gender": "Masculino",
    "telephone": "7231797337",
    "email": "aries@test.mx",
    "distributor_number": "12345",
    "folio": "67890",
    "regimen_fiscal": "fisica",
    "color": "Blue",
    "segment": "Motorcycles",
    "model_group": "Sports"
  },
  "missing_fields": []
}
```

### Partial success (some fields missing)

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

### Auth error — missing API key (401)

```json
{
  "detail": "Missing API key."
}
```

### Auth error — invalid API key (403)

```json
{
  "detail": "Access denied: Credentials are invalid."
}
```

### Unsupported file type (400)

```json
{
  "detail": "File type not allowed: text/plain. Only PDF, JPG and PNG."
}
```

### Rate limit exceeded (429)

```json
{
  "error": "Rate limit exceeded: 5 per 1 minute"
}
```
