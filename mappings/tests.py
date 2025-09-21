from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from patients.models import Patient
from doctors.models import Doctor
from .models import PatientDoctorMapping

User = get_user_model()

class MappingAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            name='Test User',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        
        self.patient = Patient.objects.create(
            name='John Doe',
            email='john@example.com',
            phone='+1234567890',
            date_of_birth='1990-01-01',
            gender='M',
            address='123 Test St',
            created_by=self.user
        )
        
        self.doctor = Doctor.objects.create(
            name='Dr. Smith',
            email='dr.smith@hospital.com',
            phone='+1987654321',
            specialization='CARD',
            license_number='MD12345',
            years_of_experience=10,
            address='456 Hospital Ave'
        )
        
        self.mapping_data = {
            'patient': self.patient.id,
            'doctor': self.doctor.id,
            'notes': 'Regular checkup'
        }

    def test_create_mapping(self):
        """Test creating a patient-doctor mapping"""
        response = self.client.post('/api/mappings/', self.mapping_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(PatientDoctorMapping.objects.count(), 1)

    def test_get_mappings(self):
        """Test retrieving mappings"""
        PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            notes='Regular checkup'
        )
        response = self.client.get('/api/mappings/list/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_patient_doctors(self):
        """Test retrieving doctors for a specific patient"""
        PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            notes='Regular checkup'
        )
        response = self.client.get(f'/api/mappings/{self.patient.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_delete_mapping(self):
        """Test deleting a mapping"""
        mapping = PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            notes='Regular checkup'
        )
        response = self.client.delete(f'/api/mappings/{mapping.id}/delete/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        mapping.refresh_from_db()
        self.assertFalse(mapping.is_active)