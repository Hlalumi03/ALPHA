# Quick Start Guide

## Windows (PowerShell)

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Initialize Database
```powershell
python database_utils.py create
```

### Step 3: Run the Application
```powershell
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`
Interactive docs at: `http://localhost:8000/docs`

## Database Management Commands

```powershell
# Create database tables
python database_utils.py create

# Drop all tables
python database_utils.py drop

# Reset database (drop and recreate)
python database_utils.py reset

# Show database information
python database_utils.py info

# Run migrations
alembic upgrade head

# Create a new migration
alembic revision --autogenerate -m "description"

# Revert one migration
alembic downgrade -1
```

## Testing the API

### Register a User
```powershell
$body = @{
    name = "John"
    surname = "Doe"
    email = "john@example.com"
    password = "securepassword123"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/auth/register" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### Login a User
```powershell
$body = @{
    email = "john@example.com"
    password = "securepassword123"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/auth/login" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

## Features Implemented

✅ SQLite Database with SQLAlchemy
✅ Alembic Migrations
✅ User Registration & Login
✅ Password Hashing with bcrypt
✅ JWT Authentication
✅ Clean Architecture
✅ Dependency Injection
✅ Async/Await Support
✅ Email Validation
✅ Audit Timestamps

## File Structure

```
Alpha/
├── app/                           # Application code
│   ├── domain/                   # Business logic
│   ├── application/              # Use cases
│   ├── infrastructure/           # Database & external services
│   ├── presentation/             # API routes
│   └── shared/                   # Configuration & exceptions
├── alembic/                       # Database migrations
├── main.py                        # FastAPI entry point
├── database_utils.py              # Database management
├── requirements.txt               # Python dependencies
├── .env                           # Environment variables
├── README.md                      # Main documentation
├── DATABASE_SETUP.md              # Database guide
└── QUICKSTART.md                  # This file
```

## Environment Variables (.env)

```env
SECRET_KEY=your-super-secret-key
DATABASE_URL=sqlite:///./app.db
ASYNC_DATABASE_URL=sqlite+aiosqlite:///./app.db
```

## Troubleshooting

### Database not found
```powershell
python database_utils.py create
```

### Port already in use
```powershell
uvicorn main:app --reload --port 8001
```

### Migration conflicts
```powershell
alembic current  # Check current version
alembic history  # View all migrations
```

### Reset everything
```powershell
python database_utils.py reset
```

## Next Steps

1. Read [DATABASE_SETUP.md](DATABASE_SETUP.md) for detailed database documentation
2. Read [README.md](README.md) for architecture and API documentation
3. Explore the Swagger UI at `http://localhost:8000/docs`
4. Start the application and test the endpoints
