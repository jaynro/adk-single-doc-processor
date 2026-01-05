from typing import List, Optional
from pydantic import BaseModel, Field

class FieldMetadata(BaseModel):
    value: str = Field(..., description="The extracted value of the field.")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence score between 0 and 1.")
    reasoning: str = Field(..., description="Explanation of how the value was derived or why it's missing.")

class CoverageInfo(BaseModel):
    subject_of_insurance: FieldMetadata
    amount: FieldMetadata
    coinsurance_pct: Optional[FieldMetadata] = None
    valuation: Optional[FieldMetadata] = None
    causes_of_loss: Optional[FieldMetadata] = None
    deductible: Optional[FieldMetadata] = None

class PremisesInfo(BaseModel):
    premises_number: FieldMetadata
    building_number: FieldMetadata
    street_address: FieldMetadata
    coverage_information: List[CoverageInfo] = Field(default_factory=list)

class ACORDFormData(BaseModel):
    """
    Representation of ACORD 140 data.
    """
    agency_name: Optional[FieldMetadata] = None
    named_insured: Optional[FieldMetadata] = None
    effective_date: Optional[FieldMetadata] = None
    expiration_date: Optional[FieldMetadata] = None
    
    premises_information: List[PremisesInfo] = Field(default_factory=list, description="List of premises and their coverages")
    
    # Keeping 'locations' deprecated or removing? 
    # The prompt implies I should VALIDATE nested fields. 
    # I'll remove the old 'locations' field to avoid confusion since I'm rewriting the agent.
    
class PDFContent(BaseModel):
    filename: str
    text_content: str
    page_count: int
    acord_data: Optional[ACORDFormData] = None
    summary: Optional[str] = None
    key_topics: Optional[List[str]] = None
