from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# ========== User Schemas ==========
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "patient"  # 'patient' or 'doctor'

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    user_id: int
    username: str
    email: str
    role: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

# ========== Daily Log Schemas ==========
class DailyLogCreate(BaseModel):
    mood_level: int  # 1-10
    stress_level: int  # 1-10
    sleep_hours: float
    sleep_quality: int  # 1-5
    notes: Optional[str] = None

class DailyLogUpdate(BaseModel):
    mood_level: Optional[int] = None
    stress_level: Optional[int] = None
    sleep_hours: Optional[float] = None
    sleep_quality: Optional[int] = None
    notes: Optional[str] = None

class DailyLogResponse(BaseModel):
    log_id: int
    user_id: int
    date: datetime
    mood_level: int
    stress_level: int
    sleep_hours: float
    sleep_quality: int
    notes: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# ========== Advice Library Schemas ==========
class AdviceCreate(BaseModel):
    category: str
    title: str
    content: str
    tags: Optional[str] = None

class AdviceResponse(BaseModel):
    advice_id: int
    category: str
    title: str
    content: str
    tags: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# ========== User Settings Schemas ==========
class UserSettingsCreate(BaseModel):
    email_notifications: bool = True
    notification_frequency: str = "daily"
    notification_time: str = "09:00"

class UserSettingsUpdate(BaseModel):
    email_notifications: Optional[bool] = None
    notification_frequency: Optional[str] = None
    notification_time: Optional[str] = None

class UserSettingsResponse(BaseModel):
    setting_id: int
    user_id: int
    email_notifications: bool
    notification_frequency: str
    notification_time: str
    
    class Config:
        from_attributes = True

# ========== Doctor Patient Schemas ==========
class DoctorPatientCreate(BaseModel):
    patient_id: int

class DoctorPatientResponse(BaseModel):
    doctor_patient_id: int
    doctor_id: int
    patient_id: int
    
    class Config:
        from_attributes = True
