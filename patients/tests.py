from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import Patient

User = get_user_model()

class PatientAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            name='Test User',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        
        self.patient_data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'phone': '+1234567890',
            'date_of_birth': '1990-01-01',
            'gender': 'M',
            'address': '123 Test St',
            'medical_history': 'No allergies'
        }

    def test_create_patient(self):
        """Test creating a new patient"""
        response = self.client.post('/api/patients/', self.patient_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 1)
        self.assertEqual(Patient.objects.first().created_by, self.user)

    def test_get_patients(self):
        """Test retrieving patients"""
        Patient.objects.create(
            name='Jane Doe',
            email='jane@example.com',
            phone='+1234567890',
            date_of_birth='1990-01-01',
            gender='F',
            address='123 Test St',
            created_by=self.user
        )
        response = self.client.get('/api/patients/list/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_patient_detail(self):
        """Test retrieving a specific patient"""
        patient = Patient.objects.create(
            name='Jane Doe',
            email='jane@example.com',
            phone='+1234567890',
            date_of_birth='1990-01-01',
            gender='F',
            address='123 Test St',
            created_by=self.user
        )
        response = self.client.get(f'/api/patients/{patient.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Jane Doe')

    def test_update_patient(self):
        """Test updating a patient"""
        patient = Patient.objects.create(
            name='Jane Doe',
            email='jane@example.com',
            phone='+1234567890',
            date_of_birth='1990-01-01',
            gender='F',
            address='123 Test St',
            created_by=self.user
        )
        update_data = {'name': 'Jane Smith'}
        response = self.client.put(f'/api/patients/{patient.id}/update/', update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        patient.refresh_from_db()
        self.assertEqual(patient.name, 'Jane Smith')

    def test_delete_patient(self):
        """Test deleting a patient"""
        patient = Patient.objects.create(
            name='Jane Doe',
            email='jane@example.com',
            phone='+1234567890',
            date_of_birth='1990-01-01',
            gender='F',
            address='123 Test St',
            created_by=self.user
        )
        response = self.client.delete(f'/api/patients/{patient.id}/delete/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Patient.objects.count(), 0)