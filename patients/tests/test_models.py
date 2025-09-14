from django.test import TestCase
from django.core.exceptions import ValidationError
from datetime import date, timedelta
from patients.models import Patient, GenderChoices, EthnicBackgroundChoices


class PatientModelTest(TestCase):
    """Test case for the Patient model."""
    
    def setUp(self):
        """Set up test data."""
        self.patient_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'dob': date(1990, 1, 1),
            'sex': GenderChoices.MALE,
            'ethnic_background': EthnicBackgroundChoices.WHITE,
        }
        self.patient = Patient.objects.create(**self.patient_data)
    
    def test_patient_creation(self):
        """Test that a patient can be created."""
        self.assertEqual(self.patient.first_name, 'John')
        self.assertEqual(self.patient.last_name, 'Doe')
        self.assertEqual(self.patient.dob, date(1990, 1, 1))
        self.assertEqual(self.patient.sex, GenderChoices.MALE)
        self.assertEqual(self.patient.ethnic_background, EthnicBackgroundChoices.WHITE)
    
    def test_patient_str_representation(self):
        """Test the string representation of a patient."""
        self.assertEqual(str(self.patient), 'John Doe')
    
    def test_dob_min_validator(self):
        """Test that date of birth cannot be before 1900."""
        patient = Patient(
            first_name='Jane',
            last_name='Doe',
            dob=date(1899, 12, 31),  # Date before 1900
            sex=GenderChoices.FEMALE,
            ethnic_background=EthnicBackgroundChoices.ASIAN,
        )
        
        # Django's full_clean() method runs all validators
        with self.assertRaises(ValidationError):
            patient.full_clean()
    
    def test_dob_max_validator(self):
        """Test that date of birth cannot be in the future."""
        future_date = date.today() + timedelta(days=1)
        patient = Patient(
            first_name='Jane',
            last_name='Doe',
            dob=future_date,  # Date in the future
            sex=GenderChoices.FEMALE,
            ethnic_background=EthnicBackgroundChoices.ASIAN,
        )
        
        # Django's full_clean() method runs all validators
        with self.assertRaises(ValidationError):
            patient.full_clean()
    
    def test_sex_choices(self):
        """Test that sex field only accepts valid choices."""
        # Test all valid choices
        for choice in GenderChoices:
            patient = Patient(
                first_name='Test',
                last_name='User',
                dob=date(2000, 1, 1),
                sex=choice,
                ethnic_background=EthnicBackgroundChoices.WHITE,
            )
            patient.full_clean()  # Should not raise ValidationError
        
        # Test invalid choice
        patient = Patient(
            first_name='Test',
            last_name='User',
            dob=date(2000, 1, 1),
            sex='X',  # Invalid choice
            ethnic_background=EthnicBackgroundChoices.WHITE,
        )
        with self.assertRaises(ValidationError):
            patient.full_clean()
    
    def test_ethnic_background_choices(self):
        """Test that ethnic_background field only accepts valid choices."""
        # Test all valid choices
        for choice in EthnicBackgroundChoices:
            patient = Patient(
                first_name='Test',
                last_name='User',
                dob=date(2000, 1, 1),
                sex=GenderChoices.MALE,
                ethnic_background=choice,
            )
            patient.full_clean()  # Should not raise ValidationError
        
        # Test invalid choice
        patient = Patient(
            first_name='Test',
            last_name='User',
            dob=date(2000, 1, 1),
            sex=GenderChoices.MALE,
            ethnic_background='X',  # Invalid choice
        )
        with self.assertRaises(ValidationError):
            patient.full_clean()
