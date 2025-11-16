from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from backend.app.database.database import init_db
from backend.app.routes import auth, daily_logs, advice, doctor

# Initialize database
init_db()

# Create FastAPI app
app = FastAPI(
    title="Mental Health Assistant API",
    description="API for mental health tracking and monitoring",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(daily_logs.router)
app.include_router(advice.router)
app.include_router(doctor.router)

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Welcome to Mental Health Assistant API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
