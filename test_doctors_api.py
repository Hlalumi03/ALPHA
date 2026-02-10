"""Test cases for doctors API"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.infrastructure.database import Base
from main import app
from app.infrastructure.database import get_db
from app.infrastructure.models import DoctorModel, AvailabilitySlotModel

# Use in-memory SQLite for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    """Override database dependency for testing"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


class TestDoctorsAPI:
    """Test suite for doctors endpoints"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup before each test"""
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)

    def test_get_all_doctors_empty(self):
        """Test getting all doctors when none exist"""
        response = client.get("/api/doctors/")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_doctor(self):
        """Test creating a new doctor"""
        doctor_data = {
            "name": "John",
            "surname": "Smith",
            "profession": "Cardiologist",
            "license_number": "MD-001",
            "availability_schedule": [
                {
                    "day_of_week": "Monday",
                    "start_time": "09:00",
                    "end_time": "17:00"
                }
            ]
        }
        response = client.post("/api/doctors/", json=doctor_data)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "John"
        assert data["surname"] == "Smith"
        assert data["profession"] == "Cardiologist"
        assert data["license_number"] == "MD-001"
        assert len(data["availability_schedule"]) == 1

    def test_create_doctor_duplicate_license(self):
        """Test creating a doctor with duplicate license number"""
        doctor_data = {
            "name": "John",
            "surname": "Smith",
            "profession": "Cardiologist",
            "license_number": "MD-001",
            "availability_schedule": []
        }
        # Create first doctor
        response1 = client.post("/api/doctors/", json=doctor_data)
        assert response1.status_code == 201

        # Try to create second doctor with same license
        response2 = client.post("/api/doctors/", json=doctor_data)
        assert response2.status_code == 400
        assert "already exists" in response2.json()["detail"]

    def test_get_doctor_by_id(self):
        """Test getting a specific doctor by ID"""
        # Create a doctor
        doctor_data = {
            "name": "Emily",
            "surname": "Johnson",
            "profession": "Neurologist",
            "license_number": "MD-002",
            "availability_schedule": [
                {
                    "day_of_week": "Wednesday",
                    "start_time": "10:00",
                    "end_time": "18:00"
                }
            ]
        }
        create_response = client.post("/api/doctors/", json=doctor_data)
        doctor_id = create_response.json()["id"]

        # Get the doctor
        response = client.get(f"/api/doctors/{doctor_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Emily"
        assert data["profession"] == "Neurologist"

    def test_get_doctor_not_found(self):
        """Test getting a non-existent doctor"""
        response = client.get("/api/doctors/999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]

    def test_get_doctors_by_profession(self):
        """Test filtering doctors by profession"""
        # Create two cardiologists
        cardiologist_data = {
            "name": "John",
            "surname": "Smith",
            "profession": "Cardiologist",
            "license_number": "MD-001",
            "availability_schedule": []
        }
        client.post("/api/doctors/", json=cardiologist_data)

        cardiologist_data["name"] = "Jane"
        cardiologist_data["license_number"] = "MD-002"
        client.post("/api/doctors/", json=cardiologist_data)

        # Create a neurologist
        neurologist_data = {
            "name": "Emily",
            "surname": "Johnson",
            "profession": "Neurologist",
            "license_number": "MD-003",
            "availability_schedule": []
        }
        client.post("/api/doctors/", json=neurologist_data)

        # Get all cardiologists
        response = client.get("/api/doctors/profession/Cardiologist")
        assert response.status_code == 200
        doctors = response.json()
        assert len(doctors) == 2
        assert all(d["profession"] == "Cardiologist" for d in doctors)

    def test_delete_doctor(self):
        """Test deleting a doctor"""
        # Create a doctor
        doctor_data = {
            "name": "Sarah",
            "surname": "Davis",
            "profession": "Dentist",
            "license_number": "DDS-001",
            "availability_schedule": []
        }
        create_response = client.post("/api/doctors/", json=doctor_data)
        doctor_id = create_response.json()["id"]

        # Delete the doctor
        response = client.delete(f"/api/doctors/{doctor_id}")
        assert response.status_code == 204

        # Verify doctor is deleted
        get_response = client.get(f"/api/doctors/{doctor_id}")
        assert get_response.status_code == 404

    def test_delete_doctor_not_found(self):
        """Test deleting a non-existent doctor"""
        response = client.delete("/api/doctors/999")
        assert response.status_code == 404

    def test_availability_schedule_format(self):
        """Test that availability schedule is properly returned"""
        doctor_data = {
            "name": "Michael",
            "surname": "Brown",
            "profession": "Orthopedic Surgeon",
            "license_number": "MD-004",
            "availability_schedule": [
                {
                    "day_of_week": "Monday",
                    "start_time": "08:00",
                    "end_time": "16:00"
                },
                {
                    "day_of_week": "Friday",
                    "start_time": "09:00",
                    "end_time": "17:00"
                }
            ]
        }
        response = client.post("/api/doctors/", json=doctor_data)
        assert response.status_code == 201
        data = response.json()
        assert len(data["availability_schedule"]) == 2
        assert data["availability_schedule"][0]["day_of_week"] == "Monday"
        assert data["availability_schedule"][0]["start_time"] == "08:00"
        assert data["availability_schedule"][1]["day_of_week"] == "Friday"
