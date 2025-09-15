from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from datetime import date
from decimal import Decimal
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
            weight=Decimal('75.50'),
            height=Decimal('180.00'),
        )
        
        self.patient2 = Patient.objects.create(
            first_name='Jane',
            last_name='Smith',
            dob=date(1995, 5, 15),
            sex=GenderChoices.FEMALE,
            ethnic_background=EthnicBackgroundChoices.ASIAN,
            weight=Decimal('62.30'),
            height=Decimal('165.50'),
        )
        
        # Define the API endpoints
        self.list_url = reverse('patient-list')
        self.detail_url = reverse('patient-detail', kwargs={'patient_id': self.patient1.pk})
    
    def test_get_patient_list(self):
        """Test retrieving a list of patients."""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check if response is paginated
        if 'results' in response.data:
            # Paginated response
            self.assertEqual(response.data['count'], 2)
            self.assertEqual(len(response.data['results']), 2)
            patient_data = response.data['results'][0]
        else:
            # Non-paginated response
            self.assertEqual(len(response.data), 2)
            patient_data = response.data[0]
        
        # Check that the display values are used for sex and ethnic_background
        self.assertEqual(patient_data['sex'], 'Male')
        self.assertEqual(patient_data['ethnic_background'], 'White')
        
        # Check that weight and height are NOT included
        self.assertNotIn('weight', patient_data)
        self.assertNotIn('height', patient_data)
    
    def test_get_patient_detail(self):
        """Test retrieving a single patient."""
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['first_name'], 'John')
        self.assertEqual(response.data['last_name'], 'Doe')
        self.assertEqual(response.data['sex'], 'Male')
        self.assertEqual(response.data['ethnic_background'], 'White')
        
        # Check that weight and height are NOT included
        self.assertNotIn('weight', response.data)
        self.assertNotIn('height', response.data)
    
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
        
        # Check that weight and height are NOT included
        self.assertNotIn('weight', response.data)
        self.assertNotIn('height', response.data)
        
        # Verify that the model still has default values for weight and height
        patient = Patient.objects.get(first_name='Robert')
        self.assertEqual(patient.weight, Decimal('0'))
        self.assertEqual(patient.height, Decimal('0'))
    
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
