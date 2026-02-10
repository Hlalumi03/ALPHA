# Doctors API Documentation

## Overview

The Doctors API provides endpoints to manage a list of doctors with their professional information and availability schedules. This allows patients to view available doctors, their specialties, and when they are available for appointments.

## Features

- **List all doctors** with their professions and availability schedules
- **Filter doctors** by profession/specialty
- **View individual doctor** details including full schedule
- **Add new doctors** with their availability information
- **Delete doctors** from the system

## API Endpoints

### 1. Get All Doctors

**GET** `/api/doctors/`

Returns a list of all doctors with their information and availability schedules.

**Response Example:**
```json
[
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
]
```

### 2. Get Doctor by ID

**GET** `/api/doctors/{doctor_id}`

Retrieves a specific doctor's information by their ID.

**Parameters:**
- `doctor_id` (integer, required): The unique identifier of the doctor

**Response:** Same as individual doctor object from endpoint 1

**Status Codes:**
- `200 OK` - Doctor found
- `404 Not Found` - Doctor does not exist

### 3. Get Doctors by Profession

**GET** `/api/doctors/profession/{profession}`

Retrieves all doctors with a specific medical specialty.

**Parameters:**
- `profession` (string, required): The medical specialty (e.g., "Cardiologist", "Neurologist", "Dentist")

**Response:** Array of doctor objects matching the profession

**Status Codes:**
- `200 OK` - Returns matching doctors (can be empty array)
- `500 Internal Server Error` - Database error

### 4. Create Doctor

**POST** `/api/doctors/`

Creates a new doctor with availability schedule.

**Request Body:**
```json
{
  "name": "Alice",
  "surname": "Martinez",
  "profession": "Dermatologist",
  "license_number": "MD-005-DERM",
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
    },
    {
      "day_of_week": "Friday",
      "start_time": "09:00",
      "end_time": "16:00"
    }
  ]
}
```

**Response:** Created doctor object with ID

**Status Codes:**
- `201 Created` - Doctor successfully created
- `400 Bad Request` - Duplicate license number
- `500 Internal Server Error` - Database error

### 5. Delete Doctor

**DELETE** `/api/doctors/{doctor_id}`

Removes a doctor from the system and their availability slots.

**Parameters:**
- `doctor_id` (integer, required): The unique identifier of the doctor

**Response:** No content (204)

**Status Codes:**
- `204 No Content` - Doctor successfully deleted
- `404 Not Found` - Doctor does not exist
- `500 Internal Server Error` - Database error

## Availability Schedule Format

The availability schedule is a list of time slots when each doctor is available for appointments.

**Format:**
```json
{
  "day_of_week": "Monday",    // Day of week (e.g., Monday, Tuesday, Wednesday, etc.)
  "start_time": "09:00",      // Start time in HH:MM format (24-hour)
  "end_time": "17:00"         // End time in HH:MM format (24-hour)
}
```

**Valid Days:** Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday

**Time Format:** HH:MM in 24-hour format (09:00, 14:30, 17:00, etc.)

## Sample Data

To populate the database with sample doctors, run:

```bash
python sample_doctors_data.py
```

This will add 5 doctors with various specialties:
- **John Smith** - Cardiologist
- **Emily Johnson** - Neurologist
- **Michael Brown** - Orthopedic Surgeon
- **Sarah Davis** - Dentist
- **Robert Wilson** - Ophthalmologist

## Database Schema

### Doctors Table
```
- id (Integer, Primary Key, Auto-increment)
- name (String, Required)
- surname (String, Required)
- profession (String, Required, Indexed)
- license_number (String, Required, Unique, Indexed)
- created_at (DateTime, Auto-set)
- updated_at (DateTime, Auto-set)
```

### Availability Slots Table
```
- id (Integer, Primary Key, Auto-increment)
- doctor_id (Integer, Foreign Key, Indexed)
- day_of_week (String, Required)
- start_time (String, Required - HH:MM format)
- end_time (String, Required - HH:MM format)
- created_at (DateTime, Auto-set)
```

## Error Handling

All endpoints return standardized error responses:

```json
{
  "detail": "Error message describing what went wrong"
}
```

Common errors:
- `400 Bad Request` - Invalid input or duplicate license number
- `404 Not Found` - Doctor not found
- `500 Internal Server Error` - Database or server error

## Example Usage with cURL

### Get all doctors
```bash
curl -X GET "http://localhost:8000/api/doctors/" \
  -H "accept: application/json"
```

### Get doctors by profession
```bash
curl -X GET "http://localhost:8000/api/doctors/profession/Cardiologist" \
  -H "accept: application/json"
```

### Create a new doctor
```bash
curl -X POST "http://localhost:8000/api/doctors/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice",
    "surname": "Martinez",
    "profession": "Dermatologist",
    "license_number": "MD-005-DERM",
    "availability_schedule": [
      {
        "day_of_week": "Monday",
        "start_time": "09:00",
        "end_time": "17:00"
      }
    ]
  }'
```

### Get specific doctor
```bash
curl -X GET "http://localhost:8000/api/doctors/1" \
  -H "accept: application/json"
```

### Delete a doctor
```bash
curl -X DELETE "http://localhost:8000/api/doctors/1" \
  -H "accept: application/json"
```

## Integration with Frontend

The frontend can use the `DoctorRepository` from the infrastructure layer to fetch doctors:

```typescript
// In frontend infrastructure/repositories/DoctorRepository.ts
async getAllDoctors(): Promise<Doctor[]> {
  const response = await this.httpClient.get('/api/doctors/');
  return response.data;
}

async getDoctorsByProfession(profession: string): Promise<Doctor[]> {
  const response = await this.httpClient.get(`/api/doctors/profession/${profession}`);
  return response.data;
}
```
