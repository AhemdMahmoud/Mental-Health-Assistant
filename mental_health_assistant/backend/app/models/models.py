from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(10), default="patient", nullable=False)  # 'patient' or 'doctor'
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)


class DailyLog(Base):
    __tablename__ = "daily_logs"
    
    log_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    date = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    mood_level = Column(Integer, nullable=False)  # 1-10 scale
    stress_level = Column(Integer, nullable=False)  # 1-10 scale
    sleep_hours = Column(Float, nullable=False)
    sleep_quality = Column(Integer, nullable=False)  # 1-5 scale
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class AdviceLibrary(Base):
    __tablename__ = "advice_library"
    
    advice_id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), nullable=False, index=True)  # stress, sleep, breathing, etc.
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    tags = Column(String(255), nullable=True)  # comma-separated tags for search
    created_at = Column(DateTime, default=datetime.utcnow)


class UserSettings(Base):
    __tablename__ = "user_settings"
    
    setting_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), unique=True, nullable=False, index=True)
    email_notifications = Column(Boolean, default=True)
    notification_frequency = Column(String(20), default="daily")  # 'daily' or 'weekly'
    notification_time = Column(String(5), default="09:00")  # HH:MM format
    created_at = Column(DateTime, default=datetime.utcnow)


class DoctorPatient(Base):
    __tablename__ = "doctor_patients"
    
    doctor_patient_id = Column(Integer, primary_key=True, index=True)
    doctor_id = Column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    patient_id = Column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
