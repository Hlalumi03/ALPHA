# User Authentication API

A clean architecture FastAPI application for user registration and login with JWT token-based authentication, SQLite database persistence, and Alembic migrations.

## Project Structure (Clean Architecture)

```
app/
├── domain/                 # Core business logic (entities, interfaces)
│   ├── entities.py         # User entity
│   └── repositories.py      # Repository interfaces
├── application/            # Use cases and application logic
│   ├── services/           # Business services
│   │   ├── password_service.py
│   │   └── token_service.py
│   └── use_cases/          # Application use cases
│       ├── register_user.py
│       └── login_user.py
├── infrastructure/         # External dependencies and implementations
│   ├── database.py         # Database configuration
│   ├── models.py           # SQLAlchemy ORM models
│   ├── repositories/       # Repository implementations
│   │   └── sqlalchemy_user_repository.py
│   └── di_container.py     # Dependency injection
├── presentation/           # HTTP layer (routes, DTOs)
│   ├── auth_routes.py      # API endpoints
│   └── dtos.py             # Request/response objects
├── shared/                 # Shared utilities and config
│   ├── config.py           # Configuration
│   └── exceptions.py       # Custom exceptions
└── __init__.py
alembic/                     # Database migrations
├── env.py
└── versions/
    └── 001_initial_migration.py
```

## Installation

1. Install the required packages:
```bash
pip install -r requirements.txt
```

2. Create `.env` file (optional):
```bash
cp .env .env.local
```

## Database Setup

The application uses SQLite with SQLAlchemy ORM and Alembic for migrations.

### Automatic Setup (on first run)
The database tables are automatically created when the application starts.

### Manual Setup
```bash
# Create tables
python database_utils.py create

# Run migrations
alembic upgrade head

# Check database info
python database_utils.py info
```

For more details, see [DATABASE_SETUP.md](DATABASE_SETUP.md)

## Running the API

Start the server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

Access the interactive API documentation at: `http://localhost:8000/docs`

## API Endpoints

### 1. Register a User
**POST** `/api/auth/register`

Request body:
```json
{
  "name": "John",
  "surname": "Doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response (201 Created):
```json
{
  "email": "john@example.com",
  "name": "John",
  "surname": "Doe"
}
```

**Error Responses:**
- 400: Email already registered
- 422: Invalid input

### 2. Login a User
**POST** `/api/auth/login`

Request body:
```json
{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error Responses:**
- 401: Invalid email or password
- 422: Invalid input

### 3. Health Check
**GET** `/health`

Response:
```json
{
  "status": "healthy"
}
```

## Architecture Benefits

- **Separation of Concerns**: Each layer has a specific responsibility
- **Domain-Driven**: Business logic is independent of frameworks
- **Testability**: Easy to unit test each component
- **Maintainability**: Clear structure makes code easier to maintain
- **Scalability**: Easy to add new features without affecting existing code
- **Dependency Injection**: Loose coupling between components
- **Database Persistence**: SQLite database for storing user profiles
- **Migration Management**: Alembic for schema version control

## Features

✅ User registration with name, surname, email, and password
✅ Email validation using Pydantic
✅ Secure password hashing with bcrypt
✅ JWT token generation on successful login
✅ Email uniqueness validation at database level
✅ User-friendly error messages
✅ Clean architecture design pattern
✅ Dependency injection container
✅ SQLite database persistence
✅ Alembic database migrations
✅ Automatic database initialization

## Database Features

- **Persistence**: User data stored in SQLite database
- **Type Safety**: SQLAlchemy ORM for safe queries
- **Migrations**: Alembic for version control of schema changes
- **Async Support**: AsyncSession for non-blocking operations
- **Indexing**: Email field indexed for fast lookups
- **Audit Trail**: Created and updated timestamps

## Security Notes

- **Change the SECRET_KEY** in `.env` to a strong random string in production
- Use environment variables for sensitive configuration
- Store passwords securely (using bcrypt hashing)
- Use HTTPS in production
- Consider adding email verification
- Add rate limiting for login attempts
- Use proper database backup strategies
- Keep Alembic migrations in version control

## Testing with cURL

Register:
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"name":"John","surname":"Doe","email":"john@example.com","password":"secure123"}'
```

Login:
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"secure123"}'
```

## Future Enhancements

- Add PostgreSQL/MySQL support for production
- Add email verification workflow
- Add refresh token mechanism
- Add user profile management endpoints
- Add role-based access control (RBAC)
- Add request logging and monitoring
- Add API rate limiting
- Add comprehensive unit and integration tests
- Add password reset functionality
- Add two-factor authentication
