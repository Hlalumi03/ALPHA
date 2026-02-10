"""Sample data for doctors"""
from app.infrastructure.database import get_db, init_db
from app.infrastructure.models import DoctorModel, AvailabilitySlotModel
from sqlalchemy.orm import Session

SAMPLE_DOCTORS = [
    {
        "name": "John",
        "surname": "Smith",
        "profession": "Cardiologist",
        "license_number": "MD-001-CARDIO",
        "availability": [
            {"day_of_week": "Monday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Tuesday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Wednesday", "start_time": "10:00", "end_time": "18:00"},
            {"day_of_week": "Friday", "start_time": "09:00", "end_time": "17:00"},
        ]
    },
    {
        "name": "Emily",
        "surname": "Johnson",
        "profession": "Neurologist",
        "license_number": "MD-002-NEURO",
        "availability": [
            {"day_of_week": "Monday", "start_time": "10:00", "end_time": "18:00"},
            {"day_of_week": "Wednesday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Thursday", "start_time": "10:00", "end_time": "18:00"},
        ]
    },
    {
        "name": "Michael",
        "surname": "Brown",
        "profession": "Orthopedic Surgeon",
        "license_number": "MD-003-ORTHO",
        "availability": [
            {"day_of_week": "Tuesday", "start_time": "08:00", "end_time": "16:00"},
            {"day_of_week": "Thursday", "start_time": "08:00", "end_time": "16:00"},
            {"day_of_week": "Friday", "start_time": "08:00", "end_time": "16:00"},
        ]
    },
    {
        "name": "Sarah",
        "surname": "Davis",
        "profession": "Dentist",
        "license_number": "DDS-001-DENT",
        "availability": [
            {"day_of_week": "Monday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Tuesday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Thursday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Friday", "start_time": "09:00", "end_time": "14:00"},
        ]
    },
    {
        "name": "Robert",
        "surname": "Wilson",
        "profession": "Ophthalmologist",
        "license_number": "MD-004-OPHTHO",
        "availability": [
            {"day_of_week": "Monday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Wednesday", "start_time": "09:00", "end_time": "17:00"},
            {"day_of_week": "Friday", "start_time": "09:00", "end_time": "17:00"},
        ]
    },
]


def populate_sample_doctors(db: Session):
    """Populate the database with sample doctor data"""
    # Check if doctors already exist
    existing_count = db.query(DoctorModel).count()
    if existing_count > 0:
        print("✓ Doctors already exist in database, skipping sample data insertion")
        return

    for doctor_data in SAMPLE_DOCTORS:
        # Create doctor
        doctor = DoctorModel(
            name=doctor_data["name"],
            surname=doctor_data["surname"],
            profession=doctor_data["profession"],
            license_number=doctor_data["license_number"],
        )

        # Add availability slots
        for slot in doctor_data["availability"]:
            availability_slot = AvailabilitySlotModel(
                day_of_week=slot["day_of_week"],
                start_time=slot["start_time"],
                end_time=slot["end_time"],
            )
            doctor.availability_schedule.append(availability_slot)

        db.add(doctor)
        print(f"✓ Added doctor: {doctor.name} {doctor.surname} ({doctor.profession})")

    db.commit()
    print(f"✓ Successfully populated {len(SAMPLE_DOCTORS)} sample doctors")


if __name__ == "__main__":
    # Initialize database and populate with sample data
    init_db()
    db = next(get_db())
    try:
        populate_sample_doctors(db)
    finally:
        db.close()
