from app.models.application import LoanApplication, MatchResult, MatchStatus
from app.models.lender import Policy
from typing import List

class MatchingEngine:
    def evaluate(self, application: LoanApplication, policies: List[Policy]) -> List[MatchResult]:
        results = []
        for policy in policies:
            result = self.evaluate_policy(application, policy)
            results.append(result)
        return results

    def evaluate_policy(self, app: LoanApplication, policy: Policy) -> MatchResult:
        reasons = []
        eligible = True
        
        # 1. Credit Score Check
        if policy.min_credit_score and app.credit_score < policy.min_credit_score:
            eligible = False
            reasons.append(f"Credit score {app.credit_score} is below minimum {policy.min_credit_score}")

        # 2. Amount Check
        if policy.max_amount and app.amount_requested > policy.max_amount:
            eligible = False
            reasons.append(f"Requested amount {app.amount_requested} exceeds maximum {policy.max_amount}")
            
        if policy.min_amount and app.amount_requested < policy.min_amount:
            eligible = False
            reasons.append(f"Requested amount {app.amount_requested} is below minimum {policy.min_amount}")

        # 3. Time in Business Check
        # Convert app years to months for comparison
        app_months_in_business = (app.years_in_business * 12)
        if policy.min_time_in_business_months and app_months_in_business < policy.min_time_in_business_months:
            eligible = False
            reasons.append(f"Time in business {app.years_in_business} years is less than required {policy.min_time_in_business_months} months")

        # 4. Custom Criteria (Simple exact match or list exclusion)
        # Example: {"excluded_industries": ["Gambling"], "allowed_states": ["CA", "NY"]}
        if policy.custom_criteria:
            excluded_industries = policy.custom_criteria.get("excluded_industries", [])
            if app.industry_code and app.industry_code in excluded_industries:
                eligible = False
                reasons.append(f"Industry {app.industry_code} is excluded")
                
            allowed_states = policy.custom_criteria.get("allowed_states", [])
            if allowed_states and app.state and app.state not in allowed_states:
                eligible = False
                reasons.append(f"State {app.state} is not in allowed list {allowed_states}")

        # Calculate Fit Score
        # Simple algorithm: Start at 100, deduct for closeness to limits? 
        # Or just 100 if eligible, 0 if not?
        # Let's do a simple one: 0 if ineligible. If eligible, higher score for better credit/revenue.
        fit_score = 0
        if eligible:
            fit_score = 50 # Base score
            # Bonus for strong credit
            if app.credit_score >= 700:
                fit_score += 20
            elif app.credit_score >= 650:
                fit_score += 10
            
            # Bonus for healthy revenue (arbitrary threshold for demo)
            if app.annual_revenue and app.annual_revenue > 1000000:
                fit_score += 20
                
            # Cap at 100
            fit_score = min(fit_score, 100)

        return MatchResult(
            application_id=app.id,
            lender_id=policy.lender_id,
            policy_id=policy.id,
            status=MatchStatus.ELIGIBLE if eligible else MatchStatus.INELIGIBLE,
            fit_score=fit_score,
            rejection_reasons=reasons
        )
