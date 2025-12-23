from sqlalchemy import Column, Integer, String, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base

class Lender(Base):
    __tablename__ = "lenders"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)

    policies = relationship("Policy", back_populates="lender", cascade="all, delete-orphan")


class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, index=True)
    lender_id = Column(Integer, ForeignKey("lenders.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    
    # Standardized criteria columns for performance/indexing
    min_credit_score = Column(Integer, nullable=True)
    max_amount = Column(Integer, nullable=True)
    min_amount = Column(Integer, nullable=True)
    min_time_in_business_months = Column(Integer, nullable=True)
    
    # Flexible criteria for specific rules (industry exclusions, state restrictions, etc.)
    # Example: {"excluded_industries": ["Gambling"], "allowed_states": ["CA", "NY"]}
    custom_criteria = Column(JSON, default={})

    lender = relationship("Lender", back_populates="policies")
