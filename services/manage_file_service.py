import logging
import pdfplumber
from fastapi import UploadFile
from services import extract_data
from schemas import ProcessFileResult

logger = logging.getLogger(__name__)

# Minimum percentage of fields that must be extracted to consider extraction successful
MIN_EXTRACTION_SUCCESS_RATE = 0.5  # 50% of fields must be found

# Process uploaded file: extract text, run extraction.
async def process_file(file: UploadFile, fields: str = None) -> ProcessFileResult:
    """
    Process uploaded file: extract text, run extraction.
    
    Args:
        file: The uploaded file (PDF, JPG, PNG)
        fields: JSON string with the list of field names to extract (e.g. '["name","email"]')
        
    Returns:
        ProcessFileResult: Object containing extracted_data, num_pages, and extraction_source
    """
    num_pages = 1 # default to 1 page
    full_text = ""
    
    # extract text from PDF
    if file.content_type == "application/pdf":
        try:
            with pdfplumber.open(file.file) as pdf:
                num_pages = len(pdf.pages)
                
                # extract text from all pages
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        full_text += text + "\n"
                        
        except Exception as exc:
            logger.error("Failed to extract text from PDF '%s': %s", file.filename, exc, exc_info=True)
            return ProcessFileResult(
                extracted_data={},
                num_pages=1,
                extraction_source="error_extracting_pdf"
            )
        finally:
            # IMPORTANT: Rewind the file so it can be read again if needed
            await file.seek(0)
    
    # try to extract data using regex patterns
    extracted_data = {}
    extraction_source = "no_extraction_performed"
    
    logger.debug("Extracted full text length: %d chars", len(full_text))
    if full_text.strip():
        # call the extraction service with the text
        extracted_data = extract_data(full_text=full_text, fields_to_extract=fields)
        
        # evaluate extraction quality
        if _is_extraction_successful(extracted_data):
            extraction_source = "local_extraction"
        else:
            extraction_source = "extraction_deficient"
    
    return ProcessFileResult(
        extracted_data=extracted_data,
        num_pages=num_pages,
        extraction_source=extraction_source 
    )

# helper internal function to determine if extraction was successful
def _is_extraction_successful(data: dict) -> bool:
    """
    Check if extraction was successful based on number of non-None fields.
    """
    if not data: return False
    
    valid_count = _count_valid_fields(data)
    total_count = len(data)
    
    if total_count == 0: return False
    
    success_rate = valid_count / total_count
    return success_rate >= MIN_EXTRACTION_SUCCESS_RATE

# helper internal function to count valid fields
def _count_valid_fields(data: dict) -> int:
    """Count fields that have non-None values."""
    return sum(1 for v in data.values() if v is not None)