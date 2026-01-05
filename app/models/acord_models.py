from typing import List, Optional, Any
from pydantic import BaseModel, Field

class FieldMetadata(BaseModel):
    value: str = Field(..., description="The extracted value of the field.")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence score between 0 and 1.")
    reasoning: str = Field(..., description="Explanation of how the value was derived or why it's missing.")

class ACORDFormData(BaseModel):
    """
    Simplified representation of ACORD 140 data.
    """
    # Example fields based on common ACORD 140 content. 
    # Since the requirements mention "ACORDFormData nested lists", we'll implement a flexible structure
    # or specific fields if known. Given the prompt context isn't fully exhaustive on the exact fields,
    # I'll include some generic key sections often found in ACORD 140 (Property).
    
    agency_name: Optional[FieldMetadata] = None
    applicant_name: Optional[FieldMetadata] = None
    effective_date: Optional[FieldMetadata] = None
    expiration_date: Optional[FieldMetadata] = None
    
    # Nested lists example (e.g., locations, coverages)
    locations: List[FieldMetadata] = Field(default_factory=list, description="List of location descriptions")
    
    # Catch-all for other fields if needed, or specific fields as they are discovered.
    # For now, sticking to the core requirements "ACORDFormData nested lists".
    
class PDFContent(BaseModel):
    filename: str
    text_content: str
    page_count: int
    acord_data: Optional[ACORDFormData] = None
    summary: Optional[str] = None
    key_topics: Optional[List[str]] = None
