from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from backend.app.models import models, schemas
from backend.app.database.database import get_db
from backend.app.utils.security import verify_token
from typing import List, Optional

router = APIRouter(prefix="/api/daily-logs", tags=["daily-logs"])

def get_current_user(authorization: str = None, db: Session = Depends(get_db)):
    """Get current user from JWT token"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )
    
    token = authorization.replace("Bearer ", "")
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    
    user_id = int(payload.get("sub"))
    user = db.query(models.User).filter(models.User.user_id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user

@router.post("/", response_model=schemas.DailyLogResponse)
def create_daily_log(
    log_data: schemas.DailyLogCreate,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Create a new daily log entry"""
    user = get_current_user(authorization, db)
    
    # Validate mood and stress levels
    if not (1 <= log_data.mood_level <= 10):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mood level must be between 1 and 10"
        )
    
    if not (1 <= log_data.stress_level <= 10):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Stress level must be between 1 and 10"
        )
    
    if not (1 <= log_data.sleep_quality <= 5):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sleep quality must be between 1 and 5"
        )
    
    if not (0 <= log_data.sleep_hours <= 24):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sleep hours must be between 0 and 24"
        )
    
    # Create new log
    db_log = models.DailyLog(
        user_id=user.user_id,
        mood_level=log_data.mood_level,
        stress_level=log_data.stress_level,
        sleep_hours=log_data.sleep_hours,
        sleep_quality=log_data.sleep_quality,
        notes=log_data.notes
    )
    
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    
    return db_log

@router.get("/", response_model=List[schemas.DailyLogResponse])
def get_daily_logs(
    days: Optional[int] = 30,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get user's daily logs for the specified number of days"""
    user = get_current_user(authorization, db)
    
    start_date = datetime.utcnow() - timedelta(days=days)
    
    logs = db.query(models.DailyLog).filter(
        (models.DailyLog.user_id == user.user_id) &
        (models.DailyLog.date >= start_date)
    ).order_by(models.DailyLog.date.desc()).all()
    
    return logs

@router.get("/today", response_model=Optional[schemas.DailyLogResponse])
def get_today_log(
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get today's log entry if exists"""
    user = get_current_user(authorization, db)
    
    today = datetime.utcnow().date()
    
    log = db.query(models.DailyLog).filter(
        (models.DailyLog.user_id == user.user_id) &
        (models.DailyLog.date >= datetime.combine(today, datetime.min.time()))
    ).first()
    
    return log

@router.get("/{log_id}", response_model=schemas.DailyLogResponse)
def get_daily_log(
    log_id: int,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get a specific daily log"""
    user = get_current_user(authorization, db)
    
    log = db.query(models.DailyLog).filter(
        (models.DailyLog.log_id == log_id) &
        (models.DailyLog.user_id == user.user_id)
    ).first()
    
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log not found"
        )
    
    return log

@router.put("/{log_id}", response_model=schemas.DailyLogResponse)
def update_daily_log(
    log_id: int,
    log_data: schemas.DailyLogUpdate,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Update a daily log entry"""
    user = get_current_user(authorization, db)
    
    log = db.query(models.DailyLog).filter(
        (models.DailyLog.log_id == log_id) &
        (models.DailyLog.user_id == user.user_id)
    ).first()
    
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log not found"
        )
    
    # Update only provided fields
    update_data = log_data.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        if value is not None:
            setattr(log, field, value)
    
    db.commit()
    db.refresh(log)
    
    return log

@router.delete("/{log_id}")
def delete_daily_log(
    log_id: int,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Delete a daily log entry"""
    user = get_current_user(authorization, db)
    
    log = db.query(models.DailyLog).filter(
        (models.DailyLog.log_id == log_id) &
        (models.DailyLog.user_id == user.user_id)
    ).first()
    
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log not found"
        )
    
    db.delete(log)
    db.commit()
    
    return {"message": "Log deleted successfully"}

@router.get("/statistics/summary", response_model=dict)
def get_log_summary(
    days: Optional[int] = 30,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get summary statistics for user's logs"""
    user = get_current_user(authorization, db)
    
    start_date = datetime.utcnow() - timedelta(days=days)
    
    logs = db.query(models.DailyLog).filter(
        (models.DailyLog.user_id == user.user_id) &
        (models.DailyLog.date >= start_date)
    ).all()
    
    if not logs:
        return {
            "total_entries": 0,
            "avg_mood": None,
            "avg_stress": None,
            "avg_sleep": None,
            "avg_sleep_quality": None
        }
    
    return {
        "total_entries": len(logs),
        "avg_mood": sum(log.mood_level for log in logs) / len(logs),
        "avg_stress": sum(log.stress_level for log in logs) / len(logs),
        "avg_sleep": sum(log.sleep_hours for log in logs) / len(logs),
        "avg_sleep_quality": sum(log.sleep_quality for log in logs) / len(logs),
        "best_mood_day": max(logs, key=lambda x: x.mood_level).date if logs else None,
        "worst_mood_day": min(logs, key=lambda x: x.mood_level).date if logs else None,
    }
