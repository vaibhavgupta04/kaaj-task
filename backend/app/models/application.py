from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey, JSON, func
from sqlalchemy.orm import relationship
import enum
from datetime import datetime
from app.core.database import Base

class ApplicationStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSED = "processed"
    ERROR = "error"

class MatchStatus(str, enum.Enum):
    ELIGIBLE = "eligible"
    INELIGIBLE = "ineligible"

class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id = Column(Integer, primary_key=True, index=True)
    business_name = Column(String, nullable=False)
    business_type = Column(String, nullable=True) # LLC, Corp, etc.
    industry_code = Column(String, nullable=True)
    years_in_business = Column(Integer, nullable=False) # Or months
    annual_revenue = Column(Integer, nullable=True)
    
    amount_requested = Column(Integer, nullable=False)
    equipment_type = Column(String, nullable=True)
    
    # Guarantor info
    credit_score = Column(Integer, nullable=False) # FICO
    zip_code = Column(String, nullable=True)
    state = Column(String, nullable=True)

    status = Column(String, default=ApplicationStatus.PENDING)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    match_results = relationship("MatchResult", back_populates="application", cascade="all, delete-orphan")


class MatchResult(Base):
    __tablename__ = "match_results"

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("loan_applications.id"), nullable=False)
    lender_id = Column(Integer, ForeignKey("lenders.id"), nullable=False)
    policy_id = Column(Integer, ForeignKey("policies.id"), nullable=False)
    
    status = Column(String, nullable=False) # ELIGIBLE / INELIGIBLE
    fit_score = Column(Integer, default=0) # 0-100
    
    # detailed reasons: ["Credit score too low", "Industry excluded", etc.]
    rejection_reasons = Column(JSON, default=[])

    application = relationship("LoanApplication", back_populates="match_results")
    lender = relationship("app.models.lender.Lender")
    policy = relationship("app.models.lender.Policy")
