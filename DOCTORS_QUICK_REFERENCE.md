# Doctors API Quick Reference

## Quick Start

### 1. Initialize Database
```bash
alembic upgrade head
```

### 2. Load Sample Data (Optional)
```bash
python sample_doctors_data.py
```

### 3. Start Server
```bash
python main.py
```

### 4. Access API
- Base URL: `http://localhost:8000/api/doctors/`
- Interactive Docs: `http://localhost:8000/docs`

## Common Operations

### Get All Doctors
```bash
curl http://localhost:8000/api/doctors/
```

### Get Doctor by ID
```bash
curl http://localhost:8000/api/doctors/1
```

### Find Doctors by Specialty
```bash
curl http://localhost:8000/api/doctors/profession/Cardiologist
```

### Create New Doctor
```bash
curl -X POST http://localhost:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice",
    "surname": "Martinez",
    "profession": "Dermatologist",
    "license_number": "MD-005-DERM",
    "availability_schedule": [
      {"day_of_week": "Monday", "start_time": "09:00", "end_time": "17:00"},
      {"day_of_week": "Wednesday", "start_time": "10:00", "end_time": "18:00"}
    ]
  }'
```

### Delete Doctor
```bash
curl -X DELETE http://localhost:8000/api/doctors/1
```

## Response Format

### Doctor Object
```json
{
  "id": 1,
  "name": "John",
  "surname": "Smith",
  "profession": "Cardiologist",
  "license_number": "MD-001-CARDIO",
  "availability_schedule": [
    {
      "day_of_week": "Monday",
      "start_time": "09:00",
      "end_time": "17:00"
    },
    {
      "day_of_week": "Wednesday",
      "start_time": "10:00",
      "end_time": "18:00"
    }
  ]
}
```

## Availability Schedule Rules

- **Days**: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday
- **Time Format**: HH:MM (24-hour, e.g., 09:00, 14:30, 17:00)
- **Multiple Slots**: Each doctor can have multiple availability slots per week

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Doctor successfully created |
| 204 | No Content - Doctor successfully deleted |
| 400 | Bad Request - Invalid data or duplicate license |
| 404 | Not Found - Doctor doesn't exist |
| 500 | Server Error - Database or server issue |

## Common Errors

| Error | Solution |
|-------|----------|
| `Doctor with license number already exists` | Use a unique license number |
| `Doctor with ID X not found` | Check that the ID is correct |
| `Error retrieving doctors` | Check database connection |

## Testing

Run the test suite:
```bash
pytest test_doctors_api.py -v
```

Test specific functionality:
```bash
pytest test_doctors_api.py::TestDoctorsAPI::test_create_doctor -v
```

## Frontend Usage Example

### React Component
```typescript
import { useEffect, useState } from 'react';
import axios from 'axios';

export function DoctorsList() {
  const [doctors, setDoctors] = useState([]);
  const [selectedProfession, setSelectedProfession] = useState('');

  useEffect(() => {
    const fetchDoctors = async () => {
      const url = selectedProfession 
        ? `/api/doctors/profession/${selectedProfession}`
        : '/api/doctors/';
      const response = await axios.get(url);
      setDoctors(response.data);
    };
    fetchDoctors();
  }, [selectedProfession]);

  return (
    <div>
      <h1>Available Doctors</h1>
      <select onChange={(e) => setSelectedProfession(e.target.value)}>
        <option value="">All Specialties</option>
        <option value="Cardiologist">Cardiologist</option>
        <option value="Neurologist">Neurologist</option>
        <option value="Dentist">Dentist</option>
      </select>

      <ul>
        {doctors.map(doctor => (
          <li key={doctor.id}>
            <h3>{doctor.name} {doctor.surname}</h3>
            <p>Specialty: {doctor.profession}</p>
            <p>License: {doctor.license_number}</p>
            <h4>Available:</h4>
            <ul>
              {doctor.availability_schedule.map((slot, idx) => (
                <li key={idx}>
                  {slot.day_of_week}: {slot.start_time} - {slot.end_time}
                </li>
              ))}
            </ul>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

## Database Migration

The migration adds two new tables:
- `doctors` - Stores doctor information
- `availability_slots` - Stores availability schedules

To rollback:
```bash
alembic downgrade -1
```

## Performance Tips

1. **Indexing**: License number and profession are indexed for faster searches
2. **Lazy Loading**: Availability slots are loaded with doctor relationships
3. **Filtering**: Use profession endpoint to filter results on server-side

## Future Enhancements

Possible additions:
- [ ] Appointment booking system
- [ ] Doctor ratings/reviews
- [ ] Specialization categories
- [ ] Working hours configuration
- [ ] Doctor availability exceptions (holidays, etc.)
- [ ] Doctor contact information
- [ ] Consultation fees
- [ ] Appointment slots management
