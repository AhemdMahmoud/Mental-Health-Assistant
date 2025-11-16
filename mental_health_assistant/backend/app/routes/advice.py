from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.app.models import models, schemas
from backend.app.database.database import get_db

router = APIRouter(prefix="/api/advice", tags=["advice"])

@router.get("/", response_model=List[schemas.AdviceResponse])
def get_all_advice(
    category: Optional[str] = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get all advice entries with optional category filter"""
    query = db.query(models.AdviceLibrary)
    
    if category:
        query = query.filter(models.AdviceLibrary.category == category)
    
    advice = query.offset(skip).limit(limit).all()
    return advice

@router.get("/search", response_model=List[schemas.AdviceResponse])
def search_advice(
    query: str,
    db: Session = Depends(get_db)
):
    """Search advice by keyword in title, content, or tags"""
    if not query or len(query) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Search query must be at least 2 characters"
        )
    
    search_term = f"%{query.lower()}%"
    
    advice = db.query(models.AdviceLibrary).filter(
        (models.AdviceLibrary.title.ilike(search_term)) |
        (models.AdviceLibrary.content.ilike(search_term)) |
        (models.AdviceLibrary.tags.ilike(search_term))
    ).all()
    
    return advice

@router.get("/category/{category}", response_model=List[schemas.AdviceResponse])
def get_advice_by_category(
    category: str,
    db: Session = Depends(get_db)
):
    """Get advice entries by specific category"""
    advice = db.query(models.AdviceLibrary).filter(
        models.AdviceLibrary.category == category
    ).all()
    
    if not advice:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No advice found for category '{category}'"
        )
    
    return advice

@router.get("/categories", response_model=List[str])
def get_categories(db: Session = Depends(get_db)):
    """Get list of all unique categories"""
    categories = db.query(models.AdviceLibrary.category).distinct().all()
    return [cat[0] for cat in categories]

@router.get("/{advice_id}", response_model=schemas.AdviceResponse)
def get_advice(
    advice_id: int,
    db: Session = Depends(get_db)
):
    """Get specific advice entry"""
    advice = db.query(models.AdviceLibrary).filter(
        models.AdviceLibrary.advice_id == advice_id
    ).first()
    
    if not advice:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Advice not found"
        )
    
    return advice

@router.post("/", response_model=schemas.AdviceResponse)
def create_advice(
    advice: schemas.AdviceCreate,
    db: Session = Depends(get_db)
):
    """Create new advice entry (admin only - in production)"""
    db_advice = models.AdviceLibrary(
        category=advice.category,
        title=advice.title,
        content=advice.content,
        tags=advice.tags
    )
    
    db.add(db_advice)
    db.commit()
    db.refresh(db_advice)
    
    return db_advice

@router.get("/related/{advice_id}", response_model=List[schemas.AdviceResponse])
def get_related_advice(
    advice_id: int,
    limit: int = 5,
    db: Session = Depends(get_db)
):
    """Get advice related to a specific entry"""
    advice = db.query(models.AdviceLibrary).filter(
        models.AdviceLibrary.advice_id == advice_id
    ).first()
    
    if not advice:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Advice not found"
        )
    
    # Get related advice from same category or with same tags
    related = db.query(models.AdviceLibrary).filter(
        (models.AdviceLibrary.category == advice.category) &
        (models.AdviceLibrary.advice_id != advice_id)
    ).limit(limit).all()
    
    return related
