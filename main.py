"""Main FastAPI application"""
from fastapi import FastAPI
from app.presentation.auth_routes import router as auth_router
from app.presentation.doctors_routes import router as doctors_router
from app.infrastructure.database import init_db, close_db

# Initialize FastAPI app
app = FastAPI(
    title="User Authentication API",
    description="A clean architecture FastAPI application for user registration and login",
    version="1.0.0"
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    """Initialize database on application startup"""
    init_db()
    print("✓ Database initialized")

@app.on_event("shutdown")
def shutdown_event():
    """Close database connection on application shutdown"""
    close_db()
    print("✓ Database closed")

# Include routers
app.include_router(auth_router)
app.include_router(doctors_router)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
