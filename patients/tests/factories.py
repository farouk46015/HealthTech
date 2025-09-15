import factory
from factory.django import DjangoModelFactory
from datetime import date, timedelta
import random
from decimal import Decimal
from patients.models import Patient, GenderChoices, EthnicBackgroundChoices


class PatientFactory(DjangoModelFactory):
    """Factory for generating Patient instances for testing."""
    
    class Meta:
        model = Patient
    
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    dob = factory.LazyFunction(lambda: date.today() - timedelta(days=random.randint(365*18, 365*80)))
    sex = factory.LazyFunction(lambda: random.choice([choice.value for choice in GenderChoices]))
    ethnic_background = factory.LazyFunction(lambda: random.choice([choice.value for choice in EthnicBackgroundChoices]))
    weight = factory.LazyFunction(lambda: Decimal(str(round(random.uniform(50.0, 100.0), 2))))
    height = factory.LazyFunction(lambda: Decimal(str(round(random.uniform(150.0, 200.0), 2))))
    
    @classmethod
    def _create(cls, model_class, *args, **kwargs):
        """Override the _create method to handle validation."""
        obj = model_class(*args, **kwargs)
        obj.save()
        return obj
