from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import List

from app.core.database import get_db
from app.models.application import LoanApplication, MatchResult, ApplicationStatus
from app.models.lender import Policy
from app.schemas.application import ApplicationCreate, ApplicationResponse
from app.services.matching_engine import MatchingEngine

router = APIRouter()
engine = MatchingEngine()

async def run_matching_logic(application_id: int, db: AsyncSession):
    # This logic runs in background (simplest "workflow")
    # Need a new session if running in background? 
    # Actually, BackgroundTasks reuse the loop but might need care with Session.
    # For safety, let's run it inline for this MVP or use a fresh session in real worker.
    # I will run it INLINE for now to guarantee result in the GET call immediately for demo.
    pass

@router.post("/", response_model=ApplicationResponse)
async def create_application(app: ApplicationCreate, db: AsyncSession = Depends(get_db)):
    db_app = LoanApplication(**app.dict(), status=ApplicationStatus.PENDING)
    db.add(db_app)
    await db.commit()
    await db.refresh(db_app)
    
    # Run Matching Engine Synchronously for MVP (or trigger background task)
    # Fetch all policies
    policies_result = await db.execute(select(Policy))
    policies = policies_result.scalars().all()
    
    matches = engine.evaluate(db_app, policies)
    
    # Save matches
    for match in matches:
        match.application_id = db_app.id # Assign ID
        db.add(match)
    
    db_app.status = ApplicationStatus.PROCESSED
    await db.commit()
    
    # Re-fetch with matches
    stmt = select(LoanApplication).options(selectinload(LoanApplication.match_results)).where(LoanApplication.id == db_app.id)
    result = await db.execute(stmt)
    return result.scalars().first()

@router.get("/{application_id}", response_model=ApplicationResponse)
async def get_application(application_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(LoanApplication).options(selectinload(LoanApplication.match_results)).where(LoanApplication.id == application_id)
    result = await db.execute(stmt)
    db_app = result.scalars().first()
    if not db_app:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_app

@router.get("/", response_model=List[ApplicationResponse])
async def list_applications(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    stmt = select(LoanApplication).options(selectinload(LoanApplication.match_results)).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()
