import re, json, logging
from typing import List, Dict, Any
from utils import REGEX_PATTERNS
from core import ensure_clean_text

logger = logging.getLogger(__name__)

# decorated function to extract data using regex patterns
@ensure_clean_text
def extract_data( full_text: str, fields_to_extract: List[str] = None) -> Dict[str, Any | None]:
    """
    Extract specified fields from text using regex patterns.
    
    Args:
        full_text: The text extracted from PDF
        fields_to_extract: List of field names to extract (defaults to all available fields)
        
    Returns:
        Dictionary with extracted data, where values can be of any type or None
    """

    # return empty if no fields specified to search
    if fields_to_extract is None or not fields_to_extract: return {}
    
    extracted_data = {}

    # if fields_to_extract is a JSON string, parse it
    if isinstance(fields_to_extract, str):
        try:
            fields_to_extract = json.loads(fields_to_extract)
        except json.JSONDecodeError:
            logger.warning("'fields' is not valid JSON, falling back to comma-split: %r", fields_to_extract)
            # fallback to splitting by comma
            fields_to_extract = fields_to_extract.split(',')

    # search only for requested fields
    for field in fields_to_extract:

        # normalize the key (lowercase) and check if we have a strategy for this field
        if (key := field.lower().strip()) in REGEX_PATTERNS:
            pattern = REGEX_PATTERNS[key]
            if (match:= re.search(pattern, full_text, re.IGNORECASE)):
                # if the regex has capture groups (), take group 1 if not, take the whole match (e.g., email)
                value = match.group(1).strip() if match.groups() else match.group(0).strip() 
                # keep all extracted values as strings to match schema expectations
                extracted_data[key] = value
            else:
                extracted_data[key] = None # not found
        else:
            # if a field is requested for which we have no rule
            extracted_data[key] = None
    return extracted_data
