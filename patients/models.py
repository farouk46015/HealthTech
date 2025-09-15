from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date, datetime

# Create your models here.


class GenderChoices(models.TextChoices):
    MALE = 'M', 'Male'
    FEMALE = 'F', 'Female'
    OTHER = 'O', 'Other'


class EthnicBackgroundChoices(models.TextChoices):
    WHITE = 'W', 'White'
    BLACK = 'B', 'Black'
    ASIAN = 'A', 'Asian'
    HISPANIC = 'H', 'Hispanic'
    OTHER = 'O', 'Other'


class Patient(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    dob = models.DateField(validators=[
        MinValueValidator(date(1900, 1, 1)),
        MaxValueValidator(limit_value=date.today, message="Date of birth cannot be in the future")
    ])
    sex = models.CharField(max_length=1, choices=GenderChoices.choices)
    ethnic_background = models.CharField(max_length=1, choices=EthnicBackgroundChoices.choices)
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    height = models.DecimalField(max_digits=5, decimal_places=2, default=0)



    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"
        
    @property
    def sex_display(self):
        """Return the human-readable value for sex field"""
        return self.get_sex_display()
        
    @property
    def ethnic_background_display(self):
        """Return the human-readable value for ethnic_background field"""
        return self.get_ethnic_background_display()
