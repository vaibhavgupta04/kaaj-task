from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class PolicyBase(BaseModel):
    name: str
    description: Optional[str] = None
    min_credit_score: Optional[int] = None
    max_amount: Optional[int] = None
    min_amount: Optional[int] = None
    min_time_in_business_months: Optional[int] = None
    custom_criteria: Dict[str, Any] = {}

class PolicyCreate(PolicyBase):
    pass

class PolicyResponse(PolicyBase):
    id: int
    lender_id: int

    class Config:
        from_attributes = True

class LenderBase(BaseModel):
    name: str
    description: Optional[str] = None

class LenderCreate(LenderBase):
    policies: List[PolicyCreate] = []

class LenderResponse(LenderBase):
    id: int
    policies: List[PolicyResponse] = []

    class Config:
        from_attributes = True
