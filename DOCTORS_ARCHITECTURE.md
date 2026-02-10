# Doctors Feature Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND (React)                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  DoctorsList | DoctorDetails | DoctorSearch Component  │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP Requests
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│                      FastAPI Backend                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │           Presentation Layer (Routes)                    │  │
│  │         app/presentation/doctors_routes.py              │  │
│  │  GET /api/doctors/                                      │  │
│  │  GET /api/doctors/{id}                                  │  │
│  │  GET /api/doctors/profession/{profession}               │  │
│  │  POST /api/doctors/                                     │  │
│  │  DELETE /api/doctors/{id}                               │  │
│  └──────────────────────────────────────────────────────────┘  │
│                         ↓                                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │       Infrastructure Layer (Database Models)             │  │
│  │      app/infrastructure/models.py                        │  │
│  │  ┌─────────────────┐      ┌──────────────────────────┐  │  │
│  │  │  DoctorModel    │ 1:N  │ AvailabilitySlotModel   │  │  │
│  │  │─────────────────│◄─────│──────────────────────────│  │  │
│  │  │ id              │      │ id                       │  │  │
│  │  │ name            │      │ doctor_id (FK)          │  │  │
│  │  │ surname         │      │ day_of_week             │  │  │
│  │  │ profession      │      │ start_time              │  │  │
│  │  │ license_number  │      │ end_time                │  │  │
│  │  │ created_at      │      │ created_at              │  │  │
│  │  │ updated_at      │      │                         │  │  │
│  │  └─────────────────┘      └──────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                         ↓                                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │        Domain Layer (Business Objects)                   │  │
│  │       app/domain/entities.py                             │  │
│  │  ┌─────────────────┐      ┌──────────────────────────┐  │  │
│  │  │  Doctor         │      │ AvailabilitySlot        │  │  │
│  │  │─────────────────│      │──────────────────────────│  │  │
│  │  │ id              │      │ day_of_week             │  │  │
│  │  │ name            │      │ start_time              │  │  │
│  │  │ surname         │      │ end_time                │  │  │
│  │  │ profession      │      │                         │  │  │
│  │  │ license_number  │      │                         │  │  │
│  │  │ schedule[]      │─────→│                         │  │  │
│  │  └─────────────────┘      └──────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                         ↓                                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │       Data Layer (Database)                              │  │
│  │       SQLite / PostgreSQL                                │  │
│  │  ┌─────────────────────────────────────────────────────┐ │  │
│  │  │  doctors table           availability_slots table   │ │  │
│  │  │ ┌───────────────────────┐ ┌─────────────────────┐  │ │  │
│  │  │ │ id (PK)               │ │ id (PK)             │  │ │  │
│  │  │ │ name                  │ │ doctor_id (FK)      │  │ │  │
│  │  │ │ surname               │ │ day_of_week         │  │ │  │
│  │  │ │ profession (indexed)  │ │ start_time          │  │ │  │
│  │  │ │ license_number (UQ)   │ │ end_time            │  │ │  │
│  │  │ │ created_at            │ │ created_at          │  │ │  │
│  │  │ │ updated_at            │ │                     │  │ │  │
│  │  │ └───────────────────────┘ └─────────────────────┘  │ │  │
│  │  └─────────────────────────────────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Example

### Getting All Doctors

```
Client Browser
    │
    ├─ GET /api/doctors/
    │
    ↓
FastAPI Router (doctors_routes.py)
    │
    ├─ get_all_doctors()
    │
    ↓
SQLAlchemy Query
    │
    ├─ db.query(DoctorModel).all()
    │
    ↓
Database
    │
    ├─ SELECT * FROM doctors;
    │ JOIN availability_slots ON doctors.id = availability_slots.doctor_id
    │
    ↓
Results
    │
    ├─ DoctorModel objects with relationships loaded
    │
    ↓
Pydantic Serialization
    │
    ├─ Convert to DoctorResponse DTOs
    │
    ↓
JSON Response
    │
    ├─ [{"id": 1, "name": "John", ...}, ...]
    │
    ↓
Client Browser
```

### Creating a Doctor

```
Client Sends
    │
    ├─ POST /api/doctors/
    │ {
    │   "name": "Alice",
    │   "surname": "Martinez",
    │   "profession": "Dermatologist",
    │   "license_number": "MD-005",
    │   "availability_schedule": [...]
    │ }
    │
    ↓
FastAPI Router (doctors_routes.py)
    │
    ├─ Validate with CreateDoctorRequest DTO
    ├─ Check for duplicate license_number
    │
    ↓
Create Domain Objects
    │
    ├─ DoctorModel + AvailabilitySlotModel instances
    │
    ↓
Database Transaction
    │
    ├─ INSERT INTO doctors (...)
    ├─ INSERT INTO availability_slots (...)
    │
    ↓
Commit & Refresh
    │
    ├─ Get the created doctor with ID
    │
    ↓
Serialize Response
    │
    ├─ Convert to DoctorResponse DTO
    │
    ↓
HTTP 201 Created
    │
    ├─ {"id": 1, "name": "Alice", ...}
    │
    ↓
Client Browser
```

## API Endpoint Routing

```
/api/doctors
├── GET  / → get_all_doctors()
│   └─ Returns: List[DoctorResponse]
│
├── POST / → create_doctor(CreateDoctorRequest)
│   └─ Returns: DoctorResponse (201 Created)
│
├── GET /{doctor_id} → get_doctor_by_id(doctor_id)
│   └─ Returns: DoctorResponse
│
├── DELETE /{doctor_id} → delete_doctor(doctor_id)
│   └─ Returns: 204 No Content
│
└── GET /profession/{profession} → get_doctors_by_profession(profession)
    └─ Returns: List[DoctorResponse]
```

## DTO Structure

```
CreateDoctorRequest
├── name: str
├── surname: str
├── profession: str
├── license_number: str
└── availability_schedule: List[AvailabilitySlotResponse]
    ├── day_of_week: str
    ├── start_time: str
    └── end_time: str

        ↓ (After Processing & Storage)

DoctorResponse
├── id: int
├── name: str
├── surname: str
├── profession: str
├── license_number: str
└── availability_schedule: List[AvailabilitySlotResponse]
    ├── day_of_week: str
    ├── start_time: str
    └── end_time: str
```

## Clean Architecture Layers

```
┌─────────────────────────────────────────┐
│   PRESENTATION LAYER                    │
│   (HTTP Routes & DTOs)                  │
│   - doctors_routes.py                   │
│   - dtos.py (DoctorResponse, etc.)      │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│   APPLICATION LAYER                     │
│   (Use Cases - Optional)                │
│   - Could add business logic here       │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│   INFRASTRUCTURE LAYER                  │
│   (Database & ORM)                      │
│   - models.py (DoctorModel, etc.)       │
│   - database.py (Session management)    │
└────────────────┬────────────────────────┘
                 │
┌────────────────┴────────────────────────┐
│   DOMAIN LAYER                          │
│   (Business Objects)                    │
│   - entities.py (Doctor, etc.)          │
└─────────────────────────────────────────┘
```

## Feature Components

### 1. Doctor Management
- Create doctors with profession and license number
- Update doctor information
- Delete doctors from system
- Unique license number validation

### 2. Availability Scheduling
- Multiple time slots per doctor
- Day-based scheduling
- 24-hour time format
- Flexible schedule configuration

### 3. Search & Discovery
- Get all doctors
- Filter by profession
- Get individual doctor details

### 4. Data Persistence
- SQLAlchemy ORM
- Relationship management
- Automatic timestamps
- Indexed queries

## Technology Stack

```
Frontend
├── React (TSX)
├── TypeScript
├── Axios (HTTP Client)
└── CSS Modules

Backend
├── FastAPI
├── SQLAlchemy (ORM)
├── Pydantic (Validation)
├── SQLite/PostgreSQL (Database)
└── Alembic (Migrations)

Testing
└── pytest + TestClient
```

## Extension Points

The architecture allows for future enhancements:

1. **Appointment Booking**
   - Link to appointments
   - Available/booked slots tracking

2. **Doctor Ratings**
   - Review system
   - Rating aggregation

3. **Services & Pricing**
   - Service catalog per doctor
   - Consultation fees

4. **Exceptions & Holidays**
   - Override regular schedule
   - Holiday/vacation management

5. **Doctor Qualifications**
   - Certifications
   - Specializations
