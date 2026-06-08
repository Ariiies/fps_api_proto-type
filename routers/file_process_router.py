from fastapi import APIRouter, Depends, HTTPException, Request, File, UploadFile, Form
import logging
import asyncio

# import security and config from core module
from core import settings, validate_api_key

# import schemas
from schemas import InvoiceData, FileProcessedResponse as FPR

# import services
from services import process_file

# import limiter from main app (will be set when router is included)
# it's important to import it this way to avoid circular imports
from slowapi import Limiter
from slowapi.util import get_remote_address

# create a limiter instance for this router
limiter = Limiter(key_func=get_remote_address)

logger = logging.getLogger(__name__)

# Create the router with prefix and tags
router = APIRouter(
    prefix="/fps-api",      # all routes will start with /fps-api
    tags=["File Processing"],       # group in Swagger documentation
)

# allowed MIME types (from config)
ALLOWED_MIME_TYPES = settings.ALLOWED_MIME_TYPES

# endpoint to process uploaded file for OCR
@router.post("/process-file", response_model=FPR)
@limiter.limit("5/minute")  # rate limit: 5 requests per minute
async def process_file_endpoint(
    request: Request,  # required for rate limiter
    file: UploadFile = File(...),
    fields: str = Form(None),  # optional dynamic fields as JSON string Example: ["name", "lastname","age","folio","state","city","distributor_number","model_group","segment","color","regimen_fiscal","gender","telephone","email"]
    api_key: str = Depends(validate_api_key)  # API key validation
) -> FPR:
    """
    Process an uploaded file (PDF, JPG, PNG) and extract invoice data using OCR.
    
    **Flow:**
    1. Extracts text from PDF using pdfplumber
    2. Applies regex patterns to find specific fields
    3. If extraction is successful (≥50% fields found) → returns real data
    4. If extraction fails → returns {}
    
    - **file**: The file to process (PDF, JPG, or PNG)
    - **api_key**: Valid API key in header (X-API-Key or configured name)
    
    Returns extracted invoice data with status and any missing fields.
    """
    # validate file MIME type
    if file.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"File type not allowed: {file.content_type}. Only PDF, JPG and PNG."
        )
    
    #print(f"Received file: {file.filename} with type: {file.content_type}")
    # process the file and perform OCR (now with real extraction!)
    proceced_info = await asyncio.wait_for(
            process_file(file, fields=fields), 
            timeout=15.0
        )

    # extract data from OCR result
    extraction_source = proceced_info.extraction_source

    # create InvoiceData object from extracted data
    invoice_obj = InvoiceData(**proceced_info.extracted_data)

    # detect missing fields — only among the fields that were actually requested
    missing = [field for field, value in proceced_info.extracted_data.items() if value is None]

    # define response status based on completeness
    if len(missing) == len(proceced_info.extracted_data):
        status_response = "failed"
    elif missing:
        status_response = "partial_success"
    else:
        status_response = "success"
    message_response = f"Found {len(proceced_info.extracted_data) - len(missing)} fields. Missing {len(missing)}. Source: {extraction_source}"

    response = FPR(
        status=status_response,
        message=message_response,
        num_pages=proceced_info.num_pages,
        data=invoice_obj,
        missing_fields=missing
    )

    if settings.DEBUG:
        logger.info(
            "[%s] file=%s | pages=%d | status=%s | found=%d | missing=%d | source=%s",
            request.method,
            file.filename,
            proceced_info.num_pages,
            status_response,
            len(proceced_info.extracted_data) - len(missing),
            len(missing),
            extraction_source,
        )
        logger.info("[response] %s", response.model_dump())

    return response
