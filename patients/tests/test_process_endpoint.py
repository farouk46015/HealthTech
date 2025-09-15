from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch
from decimal import Decimal
from patients.models import Patient, GenderChoices, EthnicBackgroundChoices


class PatientProcessEndpointTest(APITestCase):
    """Test case for the Patient process endpoint."""
    
    def setUp(self):
        """Set up test data."""
        # Create a test patient
        self.patient = Patient.objects.create(
            first_name='John',
            last_name='Doe',
            dob='1990-01-01',
            sex=GenderChoices.MALE,
            ethnic_background=EthnicBackgroundChoices.WHITE,
            weight=Decimal('75.50'),
            height=Decimal('180.00'),
        )
        
        # Define the process endpoint URL
        self.process_url = reverse('patient-process', kwargs={'patient_id': self.patient.id})
        
        # Define test request data
        self.request_data = {
            "weight": {
                "value": 70,
                "unit": "kg"
            },
            "height": {
                "value": 170,
                "unit": "cm"
            }
        }
        
        # Define mock API response
        self.mock_api_response = {
            "success": True,
            "patient": {
                "weight": {
                    "value": 70,
                    "unit": "kg"
                },
                "height": {
                    "value": 1.7,
                    "unit": "m"
                }
            },
            "results": [
                {
                    "duration_30_m": "1",
                    "concentration": "10"
                }
            ]
        }
    
    @patch('patients.utils.api_service.PatientProcessService.process_patient')
    @patch('patients.utils.cache_manager.ProcessCacheManager.get_cached_result')
    @patch('patients.utils.cache_manager.ProcessCacheManager.cache_result')
    def test_process_endpoint_with_external_api(self, mock_cache_result, mock_get_cached, mock_process):
        """Test the process endpoint with a mocked external API call."""
        # Configure mocks
        mock_get_cached.return_value = None  # No cached result
        mock_process.return_value = self.mock_api_response
        mock_cache_result.return_value = True
        
        # Call the endpoint
        response = self.client.post(self.process_url, self.request_data, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, self.mock_api_response)
        
        # Verify mocks were called correctly
        mock_get_cached.assert_called_once()
        mock_process.assert_called_once_with(
            patient_id=str(self.patient.id),
            weight=70.0,
            height=1.7  # Should be converted from cm to m
        )
        mock_cache_result.assert_called_once()
    
    @patch('patients.utils.cache_manager.ProcessCacheManager.get_cached_result')
    @patch('patients.utils.api_service.PatientProcessService.process_patient')
    def test_process_endpoint_with_cache(self, mock_process, mock_get_cached):
        """Test the process endpoint with cached result."""
        # Configure mocks
        mock_get_cached.return_value = self.mock_api_response  # Return cached result
        
        # Call the endpoint
        response = self.client.post(self.process_url, self.request_data, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, self.mock_api_response)
        
        # Verify mocks were called correctly
        mock_get_cached.assert_called_once()
        mock_process.assert_not_called()  # External API should not be called
    
    def test_process_endpoint_with_invalid_data(self):
        """Test the process endpoint with invalid request data."""
        # Invalid request data (missing value)
        invalid_data = {
            "weight": {
                "unit": "kg"
            },
            "height": {
                "value": "invalid",  # Not a number
                "unit": "cm"
            }
        }
        
        # Call the endpoint
        response = self.client.post(self.process_url, invalid_data, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
