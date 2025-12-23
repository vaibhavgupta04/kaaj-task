import pytest
from app.services.matching_engine import MatchingEngine
from app.models.application import LoanApplication, MatchStatus
from app.models.lender import Policy

def test_matching_engine_eligibility():
    engine = MatchingEngine()
    
    # Policy: Min FICO 650
    policy = Policy(id=1, lender_id=1, name="Standard", min_credit_score=650)
    
    # Case 1: Eligible
    app_good = LoanApplication(id=1, credit_score=700, amount_requested=50000, years_in_business=5)
    result = engine.evaluate_policy(app_good, policy)
    assert result.status == MatchStatus.ELIGIBLE
    assert result.fit_score > 0
    
    # Case 2: Ineligible (Low Score)
    app_bad = LoanApplication(id=2, credit_score=600, amount_requested=50000, years_in_business=5)
    result = engine.evaluate_policy(app_bad, policy)
    assert result.status == MatchStatus.INELIGIBLE
    assert "below minimum 650" in result.rejection_reasons[0]

def test_custom_criteria():
    engine = MatchingEngine()
    policy = Policy(id=1, lender_id=1, name="Niche", custom_criteria={"excluded_industries": ["Gambling"]})
    
    app = LoanApplication(id=1, credit_score=700, amount_requested=10, years_in_business=1, industry_code="Gambling")
    result = engine.evaluate_policy(app, policy)
    assert result.status == MatchStatus.INELIGIBLE
    assert "Gambling" in result.rejection_reasons[0]
