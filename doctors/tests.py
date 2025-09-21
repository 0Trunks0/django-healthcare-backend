from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Doctor

User = get_user_model()

class DoctorAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            name='Test User',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        
        self.doctor_data = {
            'name': 'Dr. Smith',
            'email': 'dr.smith@hospital.com',
            'phone': '+1987654321',
            'specialization': 'CARD',
            'license_number': 'MD12345',
            'years_of_experience': 10,
            'address': '456 Hospital Ave'
        }

    def test_create_doctor(self):
        """Test creating a new doctor"""
        response = self.client.post('/api/doctors/', self.doctor_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Doctor.objects.count(), 1)

    def test_get_doctors(self):
        """Test retrieving doctors"""
        Doctor.objects.create(**self.doctor_data)
        response = self.client.get('/api/doctors/list/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_doctor_detail(self):
        """Test retrieving a specific doctor"""
        doctor = Doctor.objects.create(**self.doctor_data)
        response = self.client.get(f'/api/doctors/{doctor.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Dr. Smith')

    def test_update_doctor(self):
        """Test updating a doctor"""
        doctor = Doctor.objects.create(**self.doctor_data)
        update_data = {'name': 'Dr. Johnson'}
        response = self.client.put(f'/api/doctors/{doctor.id}/update/', update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        doctor.refresh_from_db()
        self.assertEqual(doctor.name, 'Dr. Johnson')

    def test_delete_doctor(self):
        """Test deleting a doctor"""
        doctor = Doctor.objects.create(**self.doctor_data)
        response = self.client.delete(f'/api/doctors/{doctor.id}/delete/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Doctor.objects.count(), 0)