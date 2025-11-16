from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Optional
from backend.app.models import models, schemas
from backend.app.database.database import get_db
from backend.app.utils.security import verify_token

router = APIRouter(prefix="/api/doctor", tags=["doctor"])

def get_current_doctor(authorization: str = None, db: Session = Depends(get_db)):
    """Get current doctor from JWT token"""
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
    user = db.query(models.User).filter(
        (models.User.user_id == user_id) &
        (models.User.role == "doctor")
    ).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You must be a doctor to access this endpoint"
        )
    
    return user

@router.post("/patients/{patient_id}", response_model=schemas.DoctorPatientResponse)
def add_patient(
    patient_id: int,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Add a patient to doctor's patient list"""
    doctor = get_current_doctor(authorization, db)
    
    # Verify patient exists and is a patient
    patient = db.query(models.User).filter(
        (models.User.user_id == patient_id) &
        (models.User.role == "patient")
    ).first()
    
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    # Check if already assigned
    existing = db.query(models.DoctorPatient).filter(
        (models.DoctorPatient.doctor_id == doctor.user_id) &
        (models.DoctorPatient.patient_id == patient_id)
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Patient already assigned to this doctor"
        )
    
    # Create assignment
    assignment = models.DoctorPatient(
        doctor_id=doctor.user_id,
        patient_id=patient_id
    )
    
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    
    return assignment

@router.get("/patients/", response_model=List[schemas.UserResponse])
def get_patients(
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get list of doctor's assigned patients"""
    doctor = get_current_doctor(authorization, db)
    
    # Get all patient IDs assigned to this doctor
    assignments = db.query(models.DoctorPatient).filter(
        models.DoctorPatient.doctor_id == doctor.user_id
    ).all()
    
    patient_ids = [a.patient_id for a in assignments]
    
    if not patient_ids:
        return []
    
    patients = db.query(models.User).filter(
        models.User.user_id.in_(patient_ids)
    ).all()
    
    return patients

@router.get("/patients/{patient_id}/data", response_model=dict)
def get_patient_data(
    patient_id: int,
    days: Optional[int] = 30,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get patient's mental health data"""
    doctor = get_current_doctor(authorization, db)
    
    # Verify doctor has access to this patient
    assignment = db.query(models.DoctorPatient).filter(
        (models.DoctorPatient.doctor_id == doctor.user_id) &
        (models.DoctorPatient.patient_id == patient_id)
    ).first()
    
    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have access to this patient's data"
        )
    
    # Get patient info
    patient = db.query(models.User).filter(
        models.User.user_id == patient_id
    ).first()
    
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    # Get patient's logs
    start_date = datetime.utcnow() - timedelta(days=days)
    logs = db.query(models.DailyLog).filter(
        (models.DailyLog.user_id == patient_id) &
        (models.DailyLog.date >= start_date)
    ).order_by(models.DailyLog.date.asc()).all()
    
    # Calculate statistics
    stats = {
        "patient_info": {
            "user_id": patient.user_id,
            "username": patient.username,
            "email": patient.email,
            "created_at": patient.created_at
        },
        "data_period": {
            "days": days,
            "start_date": start_date,
            "end_date": datetime.utcnow()
        },
        "total_entries": len(logs),
        "logs": [
            {
                "log_id": log.log_id,
                "date": log.date,
                "mood_level": log.mood_level,
                "stress_level": log.stress_level,
                "sleep_hours": log.sleep_hours,
                "sleep_quality": log.sleep_quality,
                "notes": log.notes
            }
            for log in logs
        ]
    }
    
    # Add averages if data exists
    if logs:
        stats["averages"] = {
            "mood": sum(log.mood_level for log in logs) / len(logs),
            "stress": sum(log.stress_level for log in logs) / len(logs),
            "sleep_hours": sum(log.sleep_hours for log in logs) / len(logs),
            "sleep_quality": sum(log.sleep_quality for log in logs) / len(logs)
        }
        stats["trends"] = {
            "mood_trend": "improving" if logs[-1].mood_level > logs[0].mood_level else "declining",
            "stress_trend": "decreasing" if logs[-1].stress_level < logs[0].stress_level else "increasing"
        }
    
    return stats

@router.get("/patients/{patient_id}/summary", response_model=dict)
def get_patient_summary(
    patient_id: int,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Get quick summary of patient's current status"""
    doctor = get_current_doctor(authorization, db)
    
    # Verify access
    assignment = db.query(models.DoctorPatient).filter(
        (models.DoctorPatient.doctor_id == doctor.user_id) &
        (models.DoctorPatient.patient_id == patient_id)
    ).first()
    
    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have access to this patient's data"
        )
    
    # Get latest log
    latest_log = db.query(models.DailyLog).filter(
        models.DailyLog.user_id == patient_id
    ).order_by(models.DailyLog.date.desc()).first()
    
    # Get weekly average
    week_start = datetime.utcnow() - timedelta(days=7)
    weekly_logs = db.query(models.DailyLog).filter(
        (models.DailyLog.user_id == patient_id) &
        (models.DailyLog.date >= week_start)
    ).all()
    
    summary = {
        "patient_id": patient_id,
        "last_entry": None,
        "weekly_average": {}
    }
    
    if latest_log:
        summary["last_entry"] = {
            "date": latest_log.date,
            "mood_level": latest_log.mood_level,
            "stress_level": latest_log.stress_level,
            "sleep_hours": latest_log.sleep_hours,
            "sleep_quality": latest_log.sleep_quality
        }
    
    if weekly_logs:
        summary["weekly_average"] = {
            "mood": sum(log.mood_level for log in weekly_logs) / len(weekly_logs),
            "stress": sum(log.stress_level for log in weekly_logs) / len(weekly_logs),
            "sleep_hours": sum(log.sleep_hours for log in weekly_logs) / len(weekly_logs),
            "sleep_quality": sum(log.sleep_quality for log in weekly_logs) / len(weekly_logs)
        }
    
    return summary

@router.delete("/patients/{patient_id}")
def remove_patient(
    patient_id: int,
    authorization: str = None,
    db: Session = Depends(get_db)
):
    """Remove patient from doctor's patient list"""
    doctor = get_current_doctor(authorization, db)
    
    assignment = db.query(models.DoctorPatient).filter(
        (models.DoctorPatient.doctor_id == doctor.user_id) &
        (models.DoctorPatient.patient_id == patient_id)
    ).first()
    
    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found in your patient list"
        )
    
    db.delete(assignment)
    db.commit()
    
    return {"message": "Patient removed successfully"}
