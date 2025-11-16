# API Quick Reference Guide

## Base URL
```
http://localhost:8000
```

## Authentication Routes

### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "username": "newuser",
  "email": "user@example.com",
  "password": "securepass123",
  "role": "patient"  // or "doctor"
}

Response: 200 OK
{
  "user_id": 1,
  "username": "newuser",
  "email": "user@example.com",
  "role": "patient",
  "created_at": "2025-11-16T12:00:00"
}
```

### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "patient1",
  "password": "password123"
}

Response: 200 OK
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "user_id": 1,
    "username": "patient1",
    "email": "patient1@example.com",
    "role": "patient",
    "created_at": "2025-11-16T12:00:00"
  }
}
```

### Get Current User
```http
GET /api/auth/me
Authorization: Bearer <access_token>

Response: 200 OK
{
  "user_id": 1,
  "username": "patient1",
  "email": "patient1@example.com",
  "role": "patient",
  "created_at": "2025-11-16T12:00:00"
}
```

## Daily Logs Routes

### Create Daily Log
```http
POST /api/daily-logs/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "mood_level": 7,           // 1-10
  "stress_level": 4,         // 1-10
  "sleep_hours": 7.5,
  "sleep_quality": 4,        // 1-5
  "notes": "Good day overall"
}

Response: 200 OK
{
  "log_id": 1,
  "user_id": 1,
  "date": "2025-11-16T12:00:00",
  "mood_level": 7,
  "stress_level": 4,
  "sleep_hours": 7.5,
  "sleep_quality": 4,
  "notes": "Good day overall",
  "created_at": "2025-11-16T12:00:00"
}
```

### Get User's Logs
```http
GET /api/daily-logs/?days=30
Authorization: Bearer <access_token>

Response: 200 OK
[
  {
    "log_id": 1,
    "user_id": 1,
    "date": "2025-11-16T12:00:00",
    "mood_level": 7,
    "stress_level": 4,
    "sleep_hours": 7.5,
    "sleep_quality": 4,
    "notes": "Good day overall",
    "created_at": "2025-11-16T12:00:00"
  }
]
```

### Get Today's Log
```http
GET /api/daily-logs/today
Authorization: Bearer <access_token>

Response: 200 OK (if exists)
{
  "log_id": 1,
  "user_id": 1,
  "date": "2025-11-16T12:00:00",
  "mood_level": 7,
  "stress_level": 4,
  "sleep_hours": 7.5,
  "sleep_quality": 4,
  "notes": "Good day overall",
  "created_at": "2025-11-16T12:00:00"
}

Response: 200 OK (if not exists)
null
```

### Get Specific Log
```http
GET /api/daily-logs/1
Authorization: Bearer <access_token>

Response: 200 OK
{
  "log_id": 1,
  "user_id": 1,
  "date": "2025-11-16T12:00:00",
  "mood_level": 7,
  "stress_level": 4,
  "sleep_hours": 7.5,
  "sleep_quality": 4,
  "notes": "Good day overall",
  "created_at": "2025-11-16T12:00:00"
}
```

### Update Log
```http
PUT /api/daily-logs/1
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "mood_level": 8,      // Only include fields to update
  "notes": "Updated notes"
}

Response: 200 OK
{
  "log_id": 1,
  "user_id": 1,
  "date": "2025-11-16T12:00:00",
  "mood_level": 8,
  "stress_level": 4,
  "sleep_hours": 7.5,
  "sleep_quality": 4,
  "notes": "Updated notes",
  "created_at": "2025-11-16T12:00:00"
}
```

### Delete Log
```http
DELETE /api/daily-logs/1
Authorization: Bearer <access_token>

Response: 200 OK
{
  "message": "Log deleted successfully"
}
```

### Get Statistics Summary
```http
GET /api/daily-logs/statistics/summary?days=30
Authorization: Bearer <access_token>

Response: 200 OK
{
  "total_entries": 15,
  "avg_mood": 6.8,
  "avg_stress": 4.2,
  "avg_sleep": 7.3,
  "avg_sleep_quality": 3.5,
  "best_mood_day": "2025-11-15",
  "worst_mood_day": "2025-11-10"
}
```

## Advice Routes

### Get All Advice
```http
GET /api/advice/?skip=0&limit=10
GET /api/advice/?category=Stress%20Management

Response: 200 OK
[
  {
    "advice_id": 1,
    "category": "Stress Management",
    "title": "Progressive Muscle Relaxation",
    "content": "1. Find a quiet place...",
    "tags": "stress,relaxation,muscle",
    "created_at": "2025-11-16T12:00:00"
  }
]
```

### Search Advice
```http
GET /api/advice/search?query=breathing

Response: 200 OK
[
  {
    "advice_id": 2,
    "category": "Breathing Exercises",
    "title": "Box Breathing Technique",
    "content": "1. Breathe in for a count of 4...",
    "tags": "breathing,stress,mindfulness",
    "created_at": "2025-11-16T12:00:00"
  }
]
```

### Get By Category
```http
GET /api/advice/category/Sleep%20Hygiene

Response: 200 OK
[
  {
    "advice_id": 3,
    "category": "Sleep Hygiene",
    "title": "Tips for Better Sleep",
    "content": "1. Maintain a consistent sleep schedule...",
    "tags": "sleep,hygiene,rest",
    "created_at": "2025-11-16T12:00:00"
  }
]
```

### Get All Categories
```http
GET /api/advice/categories

Response: 200 OK
[
  "Stress Management",
  "Sleep Hygiene",
  "Breathing Exercises",
  "Journaling",
  "Relaxation"
]
```

### Get Specific Advice
```http
GET /api/advice/1

Response: 200 OK
{
  "advice_id": 1,
  "category": "Stress Management",
  "title": "Progressive Muscle Relaxation",
  "content": "1. Find a quiet place...",
  "tags": "stress,relaxation,muscle",
  "created_at": "2025-11-16T12:00:00"
}
```

### Get Related Advice
```http
GET /api/advice/related/1?limit=5

Response: 200 OK
[
  {
    "advice_id": 2,
    "category": "Stress Management",
    "title": "Another stress technique",
    "content": "...",
    "tags": "stress,relaxation",
    "created_at": "2025-11-16T12:00:00"
  }
]
```

## Doctor Routes

### Get Assigned Patients
```http
GET /api/doctor/patients/
Authorization: Bearer <doctor_token>

Response: 200 OK
[
  {
    "user_id": 1,
    "username": "patient1",
    "email": "patient1@example.com",
    "role": "patient",
    "created_at": "2025-11-16T12:00:00"
  }
]
```

### Add Patient
```http
POST /api/doctor/patients/1
Authorization: Bearer <doctor_token>

Response: 200 OK
{
  "doctor_patient_id": 1,
  "doctor_id": 2,
  "patient_id": 1
}
```

### Get Patient Data
```http
GET /api/doctor/patients/1/data?days=30
Authorization: Bearer <doctor_token>

Response: 200 OK
{
  "patient_info": {
    "user_id": 1,
    "username": "patient1",
    "email": "patient1@example.com",
    "created_at": "2025-11-16T12:00:00"
  },
  "data_period": {
    "days": 30,
    "start_date": "2025-10-17T12:00:00",
    "end_date": "2025-11-16T12:00:00"
  },
  "total_entries": 15,
  "averages": {
    "mood": 6.8,
    "stress": 4.2,
    "sleep_hours": 7.3,
    "sleep_quality": 3.5
  },
  "trends": {
    "mood_trend": "improving",
    "stress_trend": "decreasing"
  },
  "logs": [...]
}
```

### Get Patient Summary
```http
GET /api/doctor/patients/1/summary
Authorization: Bearer <doctor_token>

Response: 200 OK
{
  "patient_id": 1,
  "last_entry": {
    "date": "2025-11-16T12:00:00",
    "mood_level": 7,
    "stress_level": 4,
    "sleep_hours": 7.5,
    "sleep_quality": 4
  },
  "weekly_average": {
    "mood": 6.8,
    "stress": 4.2,
    "sleep_hours": 7.3,
    "sleep_quality": 3.5
  }
}
```

### Remove Patient
```http
DELETE /api/doctor/patients/1
Authorization: Bearer <doctor_token>

Response: 200 OK
{
  "message": "Patient removed successfully"
}
```

## Health & Info Routes

### Health Check
```http
GET /health

Response: 200 OK
{
  "status": "ok"
}
```

### Root Endpoint
```http
GET /

Response: 200 OK
{
  "message": "Welcome to Mental Health Assistant API",
  "version": "1.0.0",
  "docs": "/docs"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Mood level must be between 1 and 10"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid credentials"
}
```

### 403 Forbidden
```json
{
  "detail": "You don't have access to this patient's data"
}
```

### 404 Not Found
```json
{
  "detail": "Log not found"
}
```

### 500 Server Error
```json
{
  "detail": "Internal server error"
}
```

## Testing with cURL

### Register
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123",
    "role": "patient"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "patient1",
    "password": "password123"
  }'
```

### Create Daily Log (requires token)
```bash
TOKEN="your_access_token_here"

curl -X POST http://localhost:8000/api/daily-logs/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "mood_level": 7,
    "stress_level": 4,
    "sleep_hours": 7.5,
    "sleep_quality": 4,
    "notes": "Good day"
  }'
```

## Interactive API Documentation

Visit: `http://localhost:8000/docs` (Swagger UI)
Alternative: `http://localhost:8000/redoc` (ReDoc)

Both sites allow you to test endpoints directly from your browser!
