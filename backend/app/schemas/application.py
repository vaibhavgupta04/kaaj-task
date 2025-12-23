from pydantic import BaseModel, Field, conint
from typing import Optional, List, Dict, Any
from datetime import datetime
from app.models.application import ApplicationStatus

class ApplicationBase(BaseModel):
    business_name: str
    business_type: Optional[str] = None
    industry_code: Optional[str] = None
    years_in_business: int = Field(ge=0)
    annual_revenue: Optional[int] = Field(ge=0)
    amount_requested: int = Field(gt=0)
    equipment_type: Optional[str] = None
    credit_score: int = Field(ge=300, le=850)
    zip_code: Optional[str] = None
    state: Optional[str] = None

class ApplicationCreate(ApplicationBase):
    pass

class MatchResultSchema(BaseModel):
    id: int
    lender_id: int
    lender_name: Optional[str] = None # Enriched in service
    policy_id: int
    policy_name: Optional[str] = None # Enriched
    status: str
    fit_score: int
    rejection_reasons: List[str]

    class Config:
        from_attributes = True

class ApplicationResponse(ApplicationBase):
    id: int
    status: str
    created_at: datetime
    match_results: List[MatchResultSchema] = []

    class Config:
        from_attributes = True
