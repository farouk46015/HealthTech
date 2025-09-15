from django.test import TestCase
from datetime import date
from decimal import Decimal
from patients.models import Patient, GenderChoices, EthnicBackgroundChoices
from patients.api.serializer import PatientSerializer


class PatientSerializerTest(TestCase):
    """Test case for the PatientSerializer."""
    
    def setUp(self):
        """Set up test data."""
        self.patient_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'dob': date(1990, 1, 1),
            'sex': GenderChoices.MALE,
            'ethnic_background': EthnicBackgroundChoices.WHITE,
            'weight': Decimal('75.50'),
            'height': Decimal('180.00'),
        }
        self.patient = Patient.objects.create(**self.patient_data)
        self.serializer = PatientSerializer(instance=self.patient)
    
    def test_contains_expected_fields(self):
        """Test that the serializer contains the expected fields."""
        data = self.serializer.data
        self.assertIn('id', data)
        self.assertIn('first_name', data)
        self.assertIn('last_name', data)
        self.assertIn('dob', data)
        self.assertIn('sex', data)
        self.assertIn('ethnic_background', data)
        # Weight and height should not be included in the serializer
        self.assertNotIn('weight', data)
        self.assertNotIn('height', data)
    
    def test_first_name_field_content(self):
        """Test that the first_name field content is correct."""
        data = self.serializer.data
        self.assertEqual(data['first_name'], self.patient_data['first_name'])
    
    def test_last_name_field_content(self):
        """Test that the last_name field content is correct."""
        data = self.serializer.data
        self.assertEqual(data['last_name'], self.patient_data['last_name'])
    
    def test_dob_field_content(self):
        """Test that the dob field content is correct."""
        data = self.serializer.data
        self.assertEqual(data['dob'], str(self.patient_data['dob']))
    
    def test_sex_field_content(self):
        """Test that the sex field shows the display value."""
        data = self.serializer.data
        self.assertEqual(data['sex'], 'Male')  # Should be the display value, not 'M'
    
    def test_ethnic_background_field_content(self):
        """Test that the ethnic_background field shows the display value."""
        data = self.serializer.data
        self.assertEqual(data['ethnic_background'], 'White')  # Should be the display value, not 'W'
    
    def test_create_patient_with_valid_data(self):
        """Test creating a patient with valid data."""
        serializer = PatientSerializer(data={
            'first_name': 'Jane',
            'last_name': 'Smith',
            'dob': '1995-05-15',
            'sex': GenderChoices.FEMALE,
            'ethnic_background': EthnicBackgroundChoices.ASIAN,
        })
        self.assertTrue(serializer.is_valid())
        patient = serializer.save()
        self.assertEqual(patient.first_name, 'Jane')
        self.assertEqual(patient.last_name, 'Smith')
        self.assertEqual(patient.dob, date(1995, 5, 15))
        self.assertEqual(patient.sex, GenderChoices.FEMALE)
        self.assertEqual(patient.ethnic_background, EthnicBackgroundChoices.ASIAN)
        # Weight and height should have default values
        self.assertEqual(patient.weight, Decimal('0'))
        self.assertEqual(patient.height, Decimal('0'))
    
    def test_invalid_data(self):
        """Test that the serializer validates data properly."""
        # Test with missing required fields
        serializer = PatientSerializer(data={
            'first_name': 'Jane',
            # Missing last_name and other required fields
        })
        self.assertFalse(serializer.is_valid())
        self.assertIn('last_name', serializer.errors)
        self.assertIn('dob', serializer.errors)
        self.assertIn('sex', serializer.errors)
        self.assertIn('ethnic_background', serializer.errors)
        
        # Test with invalid sex choice
        serializer = PatientSerializer(data={
            'first_name': 'Jane',
            'last_name': 'Smith',
            'dob': '1995-05-15',
            'sex': 'X',  # Invalid choice
            'ethnic_background': EthnicBackgroundChoices.ASIAN,
        })
        self.assertFalse(serializer.is_valid())
        self.assertIn('sex', serializer.errors)
