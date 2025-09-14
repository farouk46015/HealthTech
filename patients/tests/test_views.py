from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from datetime import date
from patients.models import Patient, GenderChoices, EthnicBackgroundChoices


class PatientViewSetTest(APITestCase):
    """Test case for the PatientViewSet."""
    
    def setUp(self):
        """Set up test data and client."""
        self.client = APIClient()
        
        # Create test patients
        self.patient1 = Patient.objects.create(
            first_name='John',
            last_name='Doe',
            dob=date(1990, 1, 1),
            sex=GenderChoices.MALE,
            ethnic_background=EthnicBackgroundChoices.WHITE,
        )
        
        self.patient2 = Patient.objects.create(
            first_name='Jane',
            last_name='Smith',
            dob=date(1995, 5, 15),
            sex=GenderChoices.FEMALE,
            ethnic_background=EthnicBackgroundChoices.ASIAN,
        )
        
        # Define the API endpoints
        self.list_url = reverse('patient-list')
        self.detail_url = reverse('patient-detail', kwargs={'pk': self.patient1.pk})
    
    def test_get_patient_list(self):
        """Test retrieving a list of patients."""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        
        # Check that the display values are used for sex and ethnic_background
        self.assertEqual(response.data[0]['sex'], 'Male')
        self.assertEqual(response.data[0]['ethnic_background'], 'White')
    
    def test_get_patient_detail(self):
        """Test retrieving a single patient."""
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['first_name'], 'John')
        self.assertEqual(response.data['last_name'], 'Doe')
        self.assertEqual(response.data['sex'], 'Male')
        self.assertEqual(response.data['ethnic_background'], 'White')
    
    def test_create_patient(self):
        """Test creating a new patient."""
        data = {
            'first_name': 'Robert',
            'last_name': 'Johnson',
            'dob': '1985-03-20',
            'sex': GenderChoices.MALE,
            'ethnic_background': EthnicBackgroundChoices.BLACK,
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 3)
        self.assertEqual(response.data['first_name'], 'Robert')
        self.assertEqual(response.data['last_name'], 'Johnson')
        self.assertEqual(response.data['sex'], 'Male')
        self.assertEqual(response.data['ethnic_background'], 'Black')
    
    def test_update_patient(self):
        """Test updating an existing patient."""
        data = {
            'first_name': 'Johnny',
            'last_name': 'Doe',
            'dob': '1990-01-01',
            'sex': GenderChoices.MALE,
            'ethnic_background': EthnicBackgroundChoices.WHITE,
        }
        response = self.client.put(self.detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.patient1.refresh_from_db()
        self.assertEqual(self.patient1.first_name, 'Johnny')
    
    def test_partial_update_patient(self):
        """Test partially updating an existing patient."""
        data = {
            'first_name': 'Johnny',
        }
        response = self.client.patch(self.detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.patient1.refresh_from_db()
        self.assertEqual(self.patient1.first_name, 'Johnny')
        self.assertEqual(self.patient1.last_name, 'Doe')  # Unchanged
    
    def test_delete_patient(self):
        """Test deleting a patient."""
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Patient.objects.count(), 1)
    
    def test_invalid_create_patient(self):
        """Test creating a patient with invalid data."""
        # Missing required fields
        data = {
            'first_name': 'Robert',
            # Missing other required fields
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
        # Invalid sex choice
        data = {
            'first_name': 'Robert',
            'last_name': 'Johnson',
            'dob': '1985-03-20',
            'sex': 'X',  # Invalid choice
            'ethnic_background': EthnicBackgroundChoices.BLACK,
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
