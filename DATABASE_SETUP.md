# User Authentication API - Database Setup

## Database Architecture

The application uses **SQLite** with **SQLAlchemy** ORM and **Alembic** for database migrations.

### Project Structure

```
app/
├── infrastructure/
│   ├── database.py                      # Database configuration and session management
│   ├── models.py                        # SQLAlchemy ORM models
│   └── repositories/
│       └── sqlalchemy_user_repository.py # SQLAlchemy repository implementation
alembic/
├── env.py                               # Alembic configuration
├── versions/
│   └── 001_initial_migration.py         # Initial migration script
alembic.ini                              # Alembic settings
database_utils.py                        # Database management utilities
.env                                     # Environment variables
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Load environment variables (optional, if using .env):
```bash
# PowerShell
$env:DATABASE_URL = "sqlite:///./app.db"
```

## Database Setup

### Option 1: Using database_utils.py

Create tables:
```bash
python database_utils.py create
```

Reset database:
```bash
python database_utils.py reset
```

Show database info:
```bash
python database_utils.py info
```

### Option 2: Using Alembic

Initialize database with migrations:
```bash
alembic upgrade head
```

Create a new migration:
```bash
alembic revision --autogenerate -m "description of changes"
```

View migration history:
```bash
alembic history
```

Downgrade to previous version:
```bash
alembic downgrade -1
```

## Running the Application

Start the API server:
```bash
uvicorn main:app --reload
```

The API will:
- Automatically create database tables on startup
- Be available at `http://localhost:8000`
- Have interactive docs at `http://localhost:8000/docs`

## API Endpoints

### Register a User
**POST** `/api/auth/register`

```json
{
  "name": "John",
  "surname": "Doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response (201):
```json
{
  "email": "john@example.com",
  "name": "John",
  "surname": "Doe"
}
```

### Login a User
**POST** `/api/auth/login`

```json
{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response (200):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    email VARCHAR(255) PRIMARY KEY UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL
);

CREATE UNIQUE INDEX ix_users_email ON users(email);
```

## Features

✅ SQLite database for persistent storage
✅ SQLAlchemy ORM for type-safe queries
✅ Alembic migrations for version control
✅ Async/await support for non-blocking operations
✅ Automatic database initialization on startup
✅ User profile persistence
✅ Email uniqueness validation at database level
✅ Timestamps for audit trail

## Migration Management

### Creating Migrations

After modifying models, generate a new migration:

```bash
alembic revision --autogenerate -m "Add new field to users"
```

This will create a new file in `alembic/versions/` with auto-detected schema changes.

### Applying Migrations

Apply all pending migrations:
```bash
alembic upgrade head
```

Apply specific migration:
```bash
alembic upgrade 001
```

### Reverting Migrations

Revert one migration:
```bash
alembic downgrade -1
```

Revert all migrations:
```bash
alembic downgrade base
```

## Environment Variables

Create or update `.env` file:

```env
SECRET_KEY=your-super-secret-key
DATABASE_URL=sqlite:///./app.db
ASYNC_DATABASE_URL=sqlite+aiosqlite:///./app.db
```

## Troubleshooting

### Database file location
By default, SQLite creates `app.db` in the project root. To change location:
```env
DATABASE_URL=sqlite:////full/path/to/app.db
```

### Migration conflicts
If migrations conflict, check the `alembic_version` table:
```bash
alembic current  # Show current migration version
```

### Reset database in development
```bash
python database_utils.py reset
```

## Production Considerations

- Use PostgreSQL or MySQL instead of SQLite for production
- Update connection strings in `.env`
- Enable SSL for database connections
- Set strong `SECRET_KEY`
- Use proper database backup strategies
- Implement connection pooling for better performance
- Add database query logging for monitoring
