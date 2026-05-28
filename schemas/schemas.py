from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List

# Invoice data schema — fields extracted from the processed document
class InvoiceData(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: Optional[str] = None
    lastname: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None
    state: Optional[str] = None
    gender: Optional[str] = None
    telephone: Optional[str] = None
    email: Optional[str] = None
    distributor_number: Optional[str] = None
    folio: Optional[str] = None
    regimen_fiscal: Optional[str] = None
    color: Optional[str] = None
    segment: Optional[str] = None
    model_group: Optional[str] = None

# Response schema for the file processing endpoint
class FileProcessedResponse(BaseModel):
    status: str = "success"
    message: str = ""
    num_pages: int = Field(1, description="Total number of pages processed")
    data: Optional[InvoiceData] = None
    missing_fields: List[str] = []