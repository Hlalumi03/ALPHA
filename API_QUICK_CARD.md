# 📱 Doctors API - Quick Reference Card

## 🎯 API Endpoints at a Glance

```
┌─────────────────────────────────────────────────────────────────┐
│                     DOCTORS API ENDPOINTS                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  GET /api/doctors/                                               │
│  └─ Get all doctors with schedules                              │
│  └─ Returns: List[DoctorResponse]                               │
│  └─ Status: 200 OK                                              │
│                                                                   │
│  GET /api/doctors/{doctor_id}                                    │
│  └─ Get specific doctor by ID                                   │
│  └─ Returns: DoctorResponse                                     │
│  └─ Status: 200 OK | 404 Not Found                              │
│                                                                   │
│  GET /api/doctors/profession/{profession}                        │
│  └─ Filter doctors by specialty                                 │
│  └─ Returns: List[DoctorResponse]                               │
│  └─ Status: 200 OK                                              │
│                                                                   │
│  POST /api/doctors/                                              │
│  └─ Create new doctor                                           │
│  └─ Body: CreateDoctorRequest                                   │
│  └─ Returns: DoctorResponse                                     │
│  └─ Status: 201 Created | 400 Bad Request                       │
│                                                                   │
│  DELETE /api/doctors/{doctor_id}                                 │
│  └─ Delete doctor                                               │
│  └─ Returns: (empty)                                            │
│  └─ Status: 204 No Content | 404 Not Found                      │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📋 Request/Response Format

### DoctorResponse Model
```json
{
  "id": integer,
  "name": string,
  "surname": string,
  "profession": string,
  "license_number": string,
  "availability_schedule": [
    {
      "day_of_week": string,
      "start_time": "HH:MM",
      "end_time": "HH:MM"
    }
  ]
}
```

### CreateDoctorRequest Model
```json
{
  "name": string,
  "surname": string,
  "profession": string,
  "license_number": string,
  "availability_schedule": [
    {
      "day_of_week": string,
      "start_time": "HH:MM",
      "end_time": "HH:MM"
    }
  ]
}
```

---

## 🚀 Quick Start Commands

```bash
# 1. Setup database
alembic upgrade head

# 2. Load sample data (optional)
python sample_doctors_data.py

# 3. Start server
python main.py

# 4. Run tests (optional)
pytest test_doctors_api.py -v
```

---

## 🔗 Common cURL Examples

### Get All Doctors
```bash
curl -X GET http://localhost:8000/api/doctors/
```

### Get Doctor by ID
```bash
curl -X GET http://localhost:8000/api/doctors/1
```

### Search by Profession
```bash
curl -X GET http://localhost:8000/api/doctors/profession/Cardiologist
```

### Create Doctor
```bash
curl -X POST http://localhost:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice",
    "surname": "Martinez",
    "profession": "Dermatologist",
    "license_number": "MD-005",
    "availability_schedule": [
      {
        "day_of_week": "Monday",
        "start_time": "09:00",
        "end_time": "17:00"
      }
    ]
  }'
```

### Delete Doctor
```bash
curl -X DELETE http://localhost:8000/api/doctors/1
```

---

## 📊 HTTP Status Codes

| Code | Meaning | Scenarios |
|------|---------|-----------|
| 200 | OK | GET successful |
| 201 | Created | POST successful |
| 204 | No Content | DELETE successful |
| 400 | Bad Request | Duplicate license, invalid data |
| 404 | Not Found | Doctor doesn't exist |
| 500 | Server Error | Database error |

---

## 🗓️ Availability Schedule

### Valid Days
Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday

### Time Format
24-hour format: `HH:MM` (e.g., 09:00, 14:30, 17:00)

### Example Schedule
```json
"availability_schedule": [
  {"day_of_week": "Monday", "start_time": "09:00", "end_time": "17:00"},
  {"day_of_week": "Wednesday", "start_time": "10:00", "end_time": "18:00"},
  {"day_of_week": "Friday", "start_time": "09:00", "end_time": "16:00"}
]
```

---

## 📁 File Structure

```
project/
├── app/
│   ├── domain/
│   │   └── entities.py (Doctor, AvailabilitySlot)
│   ├── infrastructure/
│   │   └── models.py (DoctorModel, AvailabilitySlotModel)
│   └── presentation/
│       ├── doctors_routes.py (5 endpoints)
│       └── dtos.py (Doctor DTOs)
├── alembic/
│   └── versions/
│       └── 002_add_doctors_table.py (migration)
├── main.py (app setup)
├── sample_doctors_data.py (sample data)
├── test_doctors_api.py (tests)
└── DOCTORS_*.md (documentation)
```

---

## 🧪 Test Commands

```bash
# Run all tests
pytest test_doctors_api.py -v

# Run specific test
pytest test_doctors_api.py::TestDoctorsAPI::test_create_doctor -v

# Run with coverage
pytest test_doctors_api.py --cov
```

---

## 🔍 Sample Data Included

```
1. John Smith - Cardiologist (MD-001-CARDIO)
2. Emily Johnson - Neurologist (MD-002-NEURO)
3. Michael Brown - Orthopedic Surgeon (MD-003-ORTHO)
4. Sarah Davis - Dentist (DDS-001-DENT)
5. Robert Wilson - Ophthalmologist (MD-004-OPHTHO)
```

---

## 🎨 Frontend Example (React)

```typescript
import { useEffect, useState } from 'react';
import axios from 'axios';

export function DoctorsList() {
  const [doctors, setDoctors] = useState([]);

  useEffect(() => {
    axios.get('/api/doctors/').then(res => setDoctors(res.data));
  }, []);

  return (
    <div>
      <h1>Available Doctors</h1>
      {doctors.map(doctor => (
        <div key={doctor.id}>
          <h3>{doctor.name} {doctor.surname}</h3>
          <p>Specialty: {doctor.profession}</p>
          <h4>Available:</h4>
          <ul>
            {doctor.availability_schedule.map((slot, idx) => (
              <li key={idx}>
                {slot.day_of_week}: {slot.start_time} - {slot.end_time}
              </li>
            ))}
          </ul>
        </div>
      ))}
    </div>
  );
}
```

---

## 🔒 Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common Error Messages
- `Doctor with license number X already exists`
- `Doctor with ID X not found`
- `Error retrieving doctors: [database error]`

---

## 📚 Documentation Files

| File | Content |
|------|---------|
| `DOCTORS_START_HERE.md` | Quick overview |
| `DOCTORS_QUICK_REFERENCE.md` | Quick guide with examples |
| `DOCTORS_API.md` | Complete API reference |
| `DOCTORS_ARCHITECTURE.md` | System design |
| `README_DOCTORS_API.md` | Full implementation summary |

---

## 🧩 Database Tables

### doctors
```
id (PK)
name
surname
profession (indexed)
license_number (unique, indexed)
created_at
updated_at
```

### availability_slots
```
id (PK)
doctor_id (FK)
day_of_week
start_time
end_time
created_at
```

---

## 🌐 Postman Collection

Import file: `Doctors_API.postman_collection.json`

Includes all 5 endpoints with example requests ready to use.

---

## 💡 Pro Tips

✅ Use profession search to filter doctors  
✅ Multiple availability slots per doctor  
✅ License numbers are unique  
✅ Times are in 24-hour format  
✅ Deleting doctor removes all schedules  
✅ All fields are validated  
✅ Check `/docs` for interactive API explorer

---

## 🎯 Next Steps

1. Review the full documentation
2. Test endpoints in `/docs` or Postman
3. Integrate with frontend
4. Consider adding:
   - Appointment booking
   - Patient ratings
   - Consultation fees
   - Doctor specializations

---

**Quick Links:**
- API Docs: `http://localhost:8000/docs`
- Server: `http://localhost:8000`
- Start: `python main.py`
- Test: `pytest test_doctors_api.py -v`

---

*Last Updated: January 18, 2026*
