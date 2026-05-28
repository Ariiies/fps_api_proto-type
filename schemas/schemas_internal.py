from dataclasses import dataclass
from typing import Dict, Any, Optional

@dataclass
class ProcessFileResult:
    """DTO (Data Transfer Object) for internal operations."""
    extracted_data: Dict[str, Optional[str]]
    num_pages: int
    extraction_source: str = "unknown"