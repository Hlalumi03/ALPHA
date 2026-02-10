# Clean Architecture Visualization

## Full Stack Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         BROWSER (localhost:3000)                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                   PRESENTATION LAYER (React)                 │  │
│  │                                                               │  │
│  │  ┌─────────────┐    ┌──────────────┐    ┌─────────────┐    │  │
│  │  │RegisterForm │    │  LoginForm   │    │  Dashboard  │    │  │
│  │  │  Component  │    │  Component   │    │ Component   │    │  │
│  │  └──────┬──────┘    └──────┬───────┘    └──────┬──────┘    │  │
│  │         │                  │                   │           │  │
│  │         └──────────────────┼───────────────────┘           │  │
│  │                            ▼                               │  │
│  │                ┌──────────────────────┐                    │  │
│  │                │  AuthContext (React) │                    │  │
│  │                │  - user              │                    │  │
│  │                │  - token             │                    │  │
│  │                │  - isAuthenticated   │                    │  │
│  │                └──────────┬───────────┘                    │  │
│  └────────────────────────────┼────────────────────────────────┘  │
│                                │                                    │
│  ┌────────────────────────────▼────────────────────────────────┐  │
│  │           APPLICATION LAYER (Business Logic)                │  │
│  │                                                               │  │
│  │  ┌──────────────────────┐      ┌──────────────────────┐    │  │
│  │  │RegisterUserUseCase   │      │LoginUserUseCase      │    │  │
│  │  │- Validates fields    │      │- Validates email     │    │  │
│  │  │- Checks password len │      │  and password        │    │  │
│  │  │- Calls repository    │      │- Calls repository    │    │  │
│  │  └──────────┬───────────┘      └──────────┬──────────┘    │  │
│  │             │                             │                │  │
│  │             └─────────────┬────────────────┘               │  │
│  │                           ▼                                │  │
│  │            ┌──────────────────────────┐                   │  │
│  │            │  DI Container            │                   │  │
│  │            │  - authRepository        │                   │  │
│  │            │  - use cases             │                   │  │
│  │            └──────────────────────────┘                   │  │
│  └────────────────────────┬──────────────────────────────────┘  │
│                           │                                      │
│  ┌────────────────────────▼──────────────────────────────────┐  │
│  │       INFRASTRUCTURE LAYER (External Services)             │  │
│  │                                                             │  │
│  │  ┌───────────────┐      ┌──────────────────────────────┐ │  │
│  │  │ AuthRepository│      │     HttpClient (Fetch)       │ │  │
│  │  │ - Implements  │──────│ - POST /api/auth/register   │ │  │
│  │  │   IAuthRepo   │      │ - POST /api/auth/login      │ │  │
│  │  └───────────────┘      └──────────────────────────────┘ │  │
│  │                                                             │  │
│  │  ┌──────────────────────────────────────────────────────┐ │  │
│  │  │     StorageService (localStorage wrapper)            │ │  │
│  │  │     - getToken()   - setToken()                      │ │  │
│  │  │     - getUser()    - setUser()                       │ │  │
│  │  │     - clear()                                        │ │  │
│  │  └──────────────────────────────────────────────────────┘ │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │                                        │
│  ┌──────────────────────▼───────────────────────────────────┐  │
│  │           DOMAIN LAYER (Types & Interfaces)              │  │
│  │                                                            │  │
│  │  type User = { email, name, surname }                    │  │
│  │  type AuthToken = { access_token, token_type }           │  │
│  │  interface IAuthRepository { register(), login() }        │  │
│  └────────────────────────────────────────────────────────────┘  │
│                         │                                         │
└─────────────────────────┼──────────────────────────────────────────┘
                          │
                          │ HTTP REST Requests
                          │ (localhost:8000)
                          ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    BACKEND (FastAPI Server)                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │         PRESENTATION LAYER (HTTP Endpoints)                    │ │
│  │                                                                 │ │
│  │  POST /api/auth/register      POST /api/auth/login            │ │
│  │  │                            │                               │ │
│  │  ├─ Request: RegisterUserRequest                              │ │
│  │  │  {name, surname, email, password}                         │ │
│  │  │  ↓                                                         │ │
│  │  │  ┌──────────────────────┐                                │ │
│  │  │  │ Pydantic Validation  │                                │ │
│  │  │  └──────────────────────┘                                │ │
│  │  │  ↓                                                         │ │
│  │  ├─ RegisterUserUseCase.execute()                           │ │
│  │  │                                                            │ │
│  │  └─ Response: UserResponse {name, surname, email}           │ │
│  │  ↓                                                            │ │
│  │  ├─ Request: LoginUserRequest {email, password}             │ │
│  │  │  ↓                                                         │ │
│  │  │  ┌──────────────────────┐                                │ │
│  │  │  │ Pydantic Validation  │                                │ │
│  │  │  └──────────────────────┘                                │ │
│  │  │  ↓                                                         │ │
│  │  ├─ LoginUserUseCase.execute()                              │ │
│  │  │                                                            │ │
│  │  └─ Response: TokenResponse {access_token, token_type}      │ │
│  └────────────────┬──────────────────────────────────────────┘ │
│                   │                                              │
│  ┌────────────────▼──────────────────────────────────────────┐  │
│  │      APPLICATION LAYER (Business Logic & Use Cases)       │  │
│  │                                                             │  │
│  │  ┌───────────────────────┐   ┌────────────────────────┐   │  │
│  │  │RegisterUserUseCase    │   │LoginUserUseCase        │   │  │
│  │  │                       │   │                        │   │  │
│  │  │1. Validate input      │   │1. Validate credentials │   │  │
│  │  │2. Hash password       │   │2. Find user            │   │  │
│  │  │3. Call repository     │   │3. Verify password      │   │  │
│  │  │4. Return user         │   │4. Generate JWT         │   │  │
│  │  │   OR raise exception  │   │5. Return token         │   │  │
│  │  └───────────┬───────────┘   └────────────┬───────────┘   │  │
│  │              │                            │                │  │
│  │   ┌──────────▼──────────┐      ┌─────────▼────────────┐   │  │
│  │   │PasswordService      │      │TokenService          │   │  │
│  │   │ - hash_password()   │      │- generate_token()    │   │  │
│  │   │ - verify_password() │      │- decode_token()      │   │  │
│  │   └─────────────────────┘      └──────────────────────┘   │  │
│  └────────────────────┬───────────────────────────────────────┘  │
│                       │                                            │
│  ┌────────────────────▼───────────────────────────────────────┐  │
│  │   INFRASTRUCTURE LAYER (Data Access & External Services)  │  │
│  │                                                             │  │
│  │  ┌──────────────────────────────────────────────────────┐ │  │
│  │  │  SQLAlchemyUserRepository (implements IUserRepository)
│  │  │                                                       │ │  │
│  │  │  - create_user(user: User) → User                   │ │  │
│  │  │  - find_by_email(email) → User | None              │ │  │
│  │  │  - find_all() → List[User]                          │ │  │
│  │  │  - update(user) → User                              │ │  │
│  │  │  - delete(id) → bool                                │ │  │
│  │  └─────────────────────┬────────────────────────────────┘ │  │
│  │                        │                                   │  │
│  │  ┌─────────────────────▼─────────────────────────────────┐│  │
│  │  │              SQLAlchemy Engine                         ││  │
│  │  │         (Session Management)                          ││  │
│  │  └──────────────────────┬──────────────────────────────────┘│  │
│  │                         │                                   │  │
│  │  ┌──────────────────────▼──────────────────────────────┐  │  │
│  │  │           Database Models (ORM)                      │  │  │
│  │  │                                                      │  │  │
│  │  │  UserModel:                                         │  │  │
│  │  │    - id: Integer (PK)                              │  │  │
│  │  │    - name: String                                  │  │  │
│  │  │    - surname: String                               │  │  │
│  │  │    - email: String (UNIQUE)                        │  │  │
│  │  │    - hashed_password: String                       │  │  │
│  │  │    - created_at: DateTime                          │  │  │
│  │  │    - updated_at: DateTime                          │  │  │
│  │  └─────────────────────┬──────────────────────────────┘  │  │
│  └──────────────────────────┼──────────────────────────────┘  │
│                             │                                  │
└─────────────────────────────┼──────────────────────────────────┘
                              │
                              ▼
                ┌──────────────────────────┐
                │    SQLite Database       │
                │    (users.db)            │
                │                          │
                │  users Table:            │
                │  id | name | surname |   │
                │  email | hashed_pass...  │
                │  created_at | updated_at │
                └──────────────────────────┘
```

---

## Layer Responsibilities Summary

### 🎯 Domain Layer (Core Business)
**No External Dependencies**
- Define entities (User)
- Define interfaces (IUserRepository, IAuthRepository)
- Type definitions
- Constants related to business domain

**Characteristic**: Pure business logic, no frameworks

---

### 📝 Application Layer (Use Cases)
**Orchestrates Domain & Infrastructure**

Frontend:
- RegisterUserUseCase
- LoginUserUseCase
- Validation logic

Backend:
- RegisterUserUseCase
- LoginUserUseCase
- Password & Token services
- Validation logic

**Characteristic**: Business rules and use case logic

---

### 🔧 Infrastructure Layer (Technical Details)
**Implements Domain Interfaces**

Frontend:
- HttpClient (Fetch API)
- AuthRepository (API calls)
- StorageService (localStorage)
- ApiConfig

Backend:
- SQLAlchemyUserRepository (database access)
- SQLAlchemy models (ORM)
- PasswordService (bcrypt)
- TokenService (JWT)

**Characteristic**: Handles external services and tools

---

### 🎨 Presentation Layer (User Interaction)
**Exposed to Users**

Frontend:
- React components (RegisterForm, LoginForm, Dashboard)
- React pages (AuthPage)
- Component styles

Backend:
- HTTP endpoints (/api/auth/register, /api/auth/login)
- Pydantic DTOs (request/response validation)

**Characteristic**: Framework-specific code for user interaction

---

### 📦 Shared Layer (Common Utilities)
**Used Across Layers**

Frontend:
- AuthContext (React state management)
- Global styles

Backend:
- Configuration
- Custom exceptions
- Logger setup

**Characteristic**: Shared utilities and constants

---

## Data Flow Diagram: User Registration

```
┌─────────────────┐
│  User fills     │
│  register form  │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│ RegisterForm Component  │
│ - Collects input        │
│ - Handles submit        │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ RegisterUserUseCase.execute()         │
│ - Validate: all fields present       │
│ - Validate: password >= 6 chars      │
│ - Call authRepository.register()     │
└────────┬─────────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│ AuthRepository.register()           │
│ - Create RegisterData object        │
│ - Call HttpClient.post()            │
│   POST /api/auth/register           │
└────────┬───────────────────────────┘
         │ (HTTP Request)
         ▼
    ┌─────────┐
    │ BACKEND │
    └────┬────┘
         │
         ▼
┌────────────────────────────────────┐
│ /api/auth/register endpoint         │
│ - Validate with Pydantic           │
│ - Parse request body               │
└────────┬───────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│ Backend RegisterUserUseCase         │
│ - Check email not exists           │
│ - Hash password with bcrypt        │
│ - Call repository.create_user()    │
└────────┬───────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│ SQLAlchemyUserRepository            │
│ - Create User entity               │
│ - Insert into database             │
│ - Return created user              │
└────────┬───────────────────────────┘
         │
         ▼
    ┌────────────────┐
    │ SQLite Database│
    │ INSERT user    │
    │ RETURN id      │
    └────────┬───────┘
             │
             ▼ (HTTP Response)
    ┌──────────────────────────────┐
    │ UserResponse {               │
    │   name, surname, email       │
    │ }                            │
    │ Status: 201 Created          │
    └──────────┬───────────────────┘
               │
               ▼
       ┌──────────────────────────────┐
       │ AuthRepository receives       │
       │ user data from API response   │
       │ Return User object           │
       └──────────┬───────────────────┘
                  │
                  ▼
       ┌──────────────────────────────┐
       │ RegisterForm Component        │
       │ - Set loading = false         │
       │ - Call context.login()        │
       │ - Store token & user          │
       └──────────┬───────────────────┘
                  │
                  ▼
       ┌──────────────────────────────┐
       │ AuthContext Updated           │
       │ - user = registered user      │
       │ - token = generated token     │
       │ - isAuthenticated = true      │
       └──────────┬───────────────────┘
                  │
                  ▼
       ┌──────────────────────────────┐
       │ StorageService.setToken()     │
       │ StorageService.setUser()      │
       │ localStorage updated          │
       └──────────┬───────────────────┘
                  │
                  ▼
       ┌──────────────────────────────┐
       │ Component Re-renders          │
       │ - Dashboard shown             │
       │ - User info displayed         │
       │ Success! ✓                    │
       └──────────────────────────────┘
```

---

## Dependency Injection Container

### Frontend DI Container
```typescript
Container (Singleton)
├── authRepository
│   └── Makes HTTP calls to backend API
├── registerUserUseCase
│   └── Uses authRepository
├── loginUserUseCase
│   └── Uses authRepository
└── Injected into components via import
```

### Backend DI Container
```python
Container (Singleton)
├── password_service
│   └── bcrypt password hashing
├── token_service
│   └── JWT token management
├── register_use_case
│   └── Uses password_service & repository
└── login_use_case
    └── Uses password_service & repository
```

---

## Communication Contract (API)

### Frontend → Backend Request Structure
```
POST /api/auth/register
Content-Type: application/json
{
  "name": "string",
  "surname": "string",
  "email": "string",
  "password": "string"
}
```

### Backend → Frontend Response Structure
```
HTTP 200/201
Content-Type: application/json
{
  "name": "string",
  "surname": "string",
  "email": "string"
}
```

---

## Error Handling Flow

```
User Action (Register/Login)
    │
    ├─ Client-side validation error?
    │  └─ Display error message (e.g., "Password must be 6+ chars")
    │
    └─ No → Make API call
       │
       └─ API Error Response?
          ├─ 400 Bad Request
          │  └─ Display error: "Email already registered"
          ├─ 401 Unauthorized
          │  └─ Display error: "Invalid credentials"
          ├─ 500 Server Error
          │  └─ Display error: "Server error, try again"
          └─ Network Error
             └─ Display error: "Connection failed"
```

---

## Component Tree (Frontend)

```
<App>
├── <AuthProvider>
│   └── <AuthPage>
│       ├── (if isAuthenticated)
│       │   └── <Dashboard />
│       │       └── Shows user profile
│       │       └── Logout button
│       │
│       └── (if !isAuthenticated)
│           ├── <RegisterForm />
│           │   ├── Name input
│           │   ├── Surname input
│           │   ├── Email input
│           │   ├── Password input
│           │   ├── Error message
│           │   ├── Loading indicator
│           │   └── Submit button
│           │
│           └── <LoginForm />
│               ├── Email input
│               ├── Password input
│               ├── Error message
│               ├── Loading indicator
│               └── Submit button
```

---

## State Management

### AuthContext State
```typescript
interface AuthContextType {
  user: User | null              // Logged-in user
  token: string | null           // JWT token
  isAuthenticated: boolean       // user && token exist
  login: (token, user) => void   // Set auth state
  logout: () => void             // Clear auth state
  setUser: (user) => void        // Update user
}
```

### Component State
```typescript
RegisterForm:
- formData: { name, surname, email, password }
- error: string                  // Error message
- loading: boolean               // API call status

LoginForm:
- credentials: { email, password }
- error: string
- loading: boolean
```

---

## Validation Layers

### Frontend (Client-side)
1. HTML5 validation (required, type=email)
2. React component validation (use case)
3. API validation (before sending request)

### Backend (Server-side)
1. Pydantic validation (request model)
2. Business logic validation (use case)
3. Database constraints (unique email)

---

This architecture ensures:
- ✅ **Separation of Concerns**: Each layer has specific responsibility
- ✅ **Testability**: Easy to test each layer independently
- ✅ **Maintainability**: Clear where to add new features
- ✅ **Scalability**: Easy to extend or replace implementations
- ✅ **Type Safety**: TypeScript on frontend, Pydantic on backend
