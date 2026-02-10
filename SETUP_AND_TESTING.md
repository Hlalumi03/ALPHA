# Complete Setup & Testing Guide

## Overview

This is a full-stack authentication application with:
- **Backend**: FastAPI with SQLAlchemy, Alembic, PostgreSQL/SQLite
- **Frontend**: React TypeScript with clean architecture
- **Architecture Pattern**: Layered/Clean Architecture on both sides

## Backend Setup (Already Completed ✓)

The backend is located in the root directory with the following structure:

```
├── main.py                              # FastAPI entry point
├── requirements.txt                     # Python dependencies
├── .env                                 # Environment configuration
├── database_utils.py                    # Database management CLI
├── app/
│   ├── domain/
│   │   ├── entities.py                 # User entity
│   │   └── repositories.py             # Repository interface
│   ├── application/
│   │   ├── services/
│   │   │   ├── password_service.py     # Password hashing
│   │   │   └── token_service.py        # JWT tokens
│   │   └── use_cases/
│   │       ├── register_user.py        # Registration logic
│   │       └── login_user.py           # Login logic
│   ├── infrastructure/
│   │   ├── database.py                 # SQLAlchemy setup
│   │   ├── models.py                   # ORM models
│   │   ├── repositories/
│   │   │   └── sqlalchemy_user_repository.py  # Repository impl
│   │   └── di_container.py             # DI container
│   ├── presentation/
│   │   ├── auth_routes.py              # API endpoints
│   │   └── dtos.py                     # Request/Response models
│   └── shared/
│       ├── config.py                   # Configuration
│       └── exceptions.py               # Custom exceptions
└── alembic/                            # Database migrations
```

### Backend Status: ✓ RUNNING

**Endpoints:**
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/` - Health check
- `GET /docs` - Swagger UI documentation

---

## Frontend Setup (Just Completed ✓)

The frontend is located in the `frontend/` directory with clean architecture:

```
frontend/
├── package.json                        # Dependencies & scripts
├── tsconfig.json                       # TypeScript configuration
├── .env                                # Environment variables
├── .gitignore                          # Git ignore rules
├── README.md                           # Frontend documentation
├── public/
│   └── index.html                      # HTML entry point
└── src/
    ├── index.tsx                       # React entry point
    ├── App.tsx                         # Main app component
    ├── index.css                       # Global styles
    ├── domain/
    │   ├── types.ts                    # Type definitions
    │   └── repositories.ts             # Repository interface
    ├── application/
    │   ├── RegisterUserUseCase.ts      # Registration logic
    │   ├── LoginUserUseCase.ts         # Login logic
    │   └── Container.ts                # DI container
    ├── infrastructure/
    │   ├── api/
    │   │   ├── ApiConfig.ts            # API configuration
    │   │   └── HttpClient.ts           # HTTP client
    │   ├── repositories/
    │   │   └── AuthRepository.ts       # API implementation
    │   └── services/
    │       └── StorageService.ts       # localStorage wrapper
    ├── presentation/
    │   ├── components/
    │   │   ├── RegisterForm.tsx        # Register form
    │   │   ├── LoginForm.tsx           # Login form
    │   │   └── Dashboard.tsx           # User dashboard
    │   ├── pages/
    │   │   └── AuthPage.tsx            # Main auth page
    │   └── styles/
    │       ├── AuthForm.css            # Form styles
    │       ├── Dashboard.css           # Dashboard styles
    │       └── AuthPage.css            # Page styles
    └── shared/
        ├── contexts/
        │   └── AuthContext.tsx         # Auth state
        └── styles/
            └── globalStyles.ts         # Global styles
```

### Frontend Status: ✓ READY FOR INSTALLATION

---

## Starting the Full Stack

### Step 1: Start the Backend (if not already running)

```powershell
# Navigate to backend root directory
cd c:\Users\sabas\Music\Alpha

# Verify virtual environment is activated (should see (venv) prompt)
# If not activated:
# .\venv\Scripts\Activate.ps1

# Start the backend server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`

Swagger UI docs at: `http://localhost:8000/docs`

### Step 2: Install Frontend Dependencies

```powershell
# Navigate to frontend directory
cd c:\Users\sabas\Music\Alpha\frontend

# Install Node.js dependencies
npm install
```

### Step 3: Start the Frontend

```powershell
# From frontend directory
npm start
```

Frontend will open at: `http://localhost:3000` (automatically)

---

## Testing the Integration

### Test 1: User Registration

1. Open frontend at `http://localhost:3000`
2. Fill in the registration form:
   - First Name: John
   - Last Name: Doe
   - Email: john.doe@example.com
   - Password: password123
3. Click "Create Profile"
4. **Expected Result**: Redirect to dashboard showing user info

### Test 2: User Login

1. On the dashboard, click "Logout"
2. Click "Login here" to switch to login form
3. Enter:
   - Email: john.doe@example.com
   - Password: password123
4. Click "Login"
5. **Expected Result**: Redirect to dashboard with user info

### Test 3: Error Handling

#### Duplicate Email Registration:
1. Try registering with an email already in database
2. **Expected Result**: Error message: "Email already registered"

#### Wrong Password Login:
1. Try logging in with correct email but wrong password
2. **Expected Result**: Error message: "Invalid credentials"

#### Validation Errors:
1. Try submitting empty form
2. **Expected Result**: HTML5 validation messages (required fields)
3. Try password less than 6 chars
4. **Expected Result**: Client-side validation error

### Test 4: Token Persistence

1. Register/Login successfully
2. Close the browser tab
3. Open `http://localhost:3000` again
4. **Expected Result**: User should still be logged in (token restored from localStorage)

### Test 5: API Integration

Monitor browser network tab to see:
- `POST http://localhost:8000/api/auth/register` - Register request
- `POST http://localhost:8000/api/auth/login` - Login request
- Response headers and body formats

---

## Architecture Benefits

### Backend Architecture:
- **Domain Layer**: Pure business entities and interfaces
- **Application Layer**: Use cases with business logic
- **Infrastructure Layer**: Database, repositories, DI
- **Presentation Layer**: HTTP endpoints and DTOs
- **Shared Layer**: Configuration and exceptions

**Benefits**:
- Easy to test (mock repositories)
- Clear separation of concerns
- Easy to swap implementations
- Database-agnostic business logic

### Frontend Architecture:
- **Domain Layer**: Type definitions and interfaces
- **Application Layer**: Use cases for registration/login
- **Infrastructure Layer**: API client and storage
- **Presentation Layer**: React components
- **Shared Layer**: React contexts and styles

**Benefits**:
- Reusable use cases
- Easy to test component logic
- Can swap API client implementation
- Type-safe throughout
- No direct API calls from components

---

## File Purposes Summary

### Backend Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app initialization and startup/shutdown events |
| `app/domain/entities.py` | User entity (pure Python dataclass) |
| `app/application/use_cases/*.py` | Business logic for registration and login |
| `app/infrastructure/database.py` | SQLAlchemy engine, session factory |
| `app/infrastructure/models.py` | SQLAlchemy ORM models (maps to database) |
| `app/presentation/auth_routes.py` | HTTP endpoints accepting requests |
| `app/presentation/dtos.py` | Pydantic models for request/response validation |

### Frontend Files

| File | Purpose |
|------|---------|
| `src/domain/types.ts` | TypeScript interfaces and types |
| `src/application/*.ts` | Use cases (business logic) |
| `src/infrastructure/api/*.ts` | HTTP client and configuration |
| `src/presentation/components/*.tsx` | React form components |
| `src/presentation/pages/*.tsx` | Page-level components |
| `src/shared/contexts/*.tsx` | React state management |

---

## Troubleshooting

### Frontend won't start

```powershell
# Clear npm cache and node_modules
cd frontend
rm -r node_modules package-lock.json
npm install
npm start
```

### Backend connection error

- Ensure backend is running on `http://localhost:8000`
- Check `.env` file has `DATABASE_URL` set correctly
- Verify database exists: `python database_utils.py info`

### CORS errors

The backend automatically allows frontend requests (configured in FastAPI).

### Database issues

```powershell
# Reset database to clean state
python database_utils.py reset

# Check database info
python database_utils.py info
```

---

## Next Steps

### Enhancements:
- [ ] Add password reset functionality
- [ ] Add email verification
- [ ] Add role-based access control (RBAC)
- [ ] Add refresh token mechanism
- [ ] Add user profile update endpoint
- [ ] Add logging to both frontend and backend
- [ ] Add comprehensive error handling UI
- [ ] Add loading spinners
- [ ] Add success notifications (Toast)
- [ ] Add form field validation feedback

### Testing:
- [ ] Add unit tests for use cases
- [ ] Add integration tests for API endpoints
- [ ] Add E2E tests with Cypress
- [ ] Add component tests with React Testing Library

### Deployment:
- [ ] Deploy backend to Heroku/AWS
- [ ] Deploy frontend to Vercel/Netlify
- [ ] Set up CI/CD pipeline
- [ ] Add production environment configuration

---

## Quick Reference Commands

```powershell
# Backend
uvicorn main:app --reload --port 8000

# Frontend
npm start                  # Start dev server
npm run build             # Build for production
npm test                  # Run tests

# Database
python database_utils.py reset     # Reset database
python database_utils.py info      # Show database info
python database_utils.py create    # Create tables
python database_utils.py drop      # Drop tables
```

---

## Contact & Support

For issues or questions:
1. Check the error message in console/terminal
2. Verify both backend and frontend are running
3. Check network tab in browser DevTools
4. Review the README files in root and frontend directories
