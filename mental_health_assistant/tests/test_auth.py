import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.database.database import SessionLocal, engine
from backend.app.models.models import Base

# Create test database
Base.metadata.create_all(bind=engine)

client = TestClient(app)

def test_register_user():
    """Test user registration"""
    response = client.post(
        "/api/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpass123",
            "role": "patient"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert data["role"] == "patient"

def test_register_duplicate_username():
    """Test registration with duplicate username"""
    # First registration
    client.post(
        "/api/auth/register",
        json={
            "username": "duplicate",
            "email": "first@example.com",
            "password": "testpass123",
            "role": "patient"
        }
    )
    
    # Second registration with same username
    response = client.post(
        "/api/auth/register",
        json={
            "username": "duplicate",
            "email": "second@example.com",
            "password": "testpass123",
            "role": "patient"
        }
    )
    assert response.status_code == 400

def test_register_invalid_role():
    """Test registration with invalid role"""
    response = client.post(
        "/api/auth/register",
        json={
            "username": "invalidrole",
            "email": "invalid@example.com",
            "password": "testpass123",
            "role": "admin"  # Invalid role
        }
    )
    assert response.status_code == 400

def test_login_success():
    """Test successful login"""
    # Register first
    client.post(
        "/api/auth/register",
        json={
            "username": "logintest",
            "email": "login@example.com",
            "password": "correctpass",
            "role": "patient"
        }
    )
    
    # Login
    response = client.post(
        "/api/auth/login",
        json={
            "username": "logintest",
            "password": "correctpass"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert data["user"]["username"] == "logintest"

def test_login_invalid_credentials():
    """Test login with invalid credentials"""
    response = client.post(
        "/api/auth/login",
        json={
            "username": "nonexistent",
            "password": "wrongpass"
        }
    )
    assert response.status_code == 401

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "version" in data
    assert "message" in data
