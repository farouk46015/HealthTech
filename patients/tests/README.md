# Patients App Tests

This directory contains tests for the Patients app, including models, serializers, and API endpoints.

## Test Structure

- `test_models.py`: Tests for the Patient model
- `test_serializers.py`: Tests for the PatientSerializer
- `test_views.py`: Tests for the PatientViewSet API endpoints
- `factories.py`: Factory classes for generating test data
- `test_runner.py`: Custom test runner configuration

## Running Tests

### Run all tests

```bash
python manage.py test patients
```

### Run specific test files

```bash
python manage.py test patients.tests.test_models
python manage.py test patients.tests.test_serializers
python manage.py test patients.tests.test_views
```

### Run a specific test class

```bash
python manage.py test patients.tests.test_models.PatientModelTest
```

### Run a specific test method

```bash
python manage.py test patients.tests.test_models.PatientModelTest.test_patient_creation
```

## Using Test Fixtures

You can load test fixtures using the `loaddata` command:

```bash
python manage.py loaddata patients/fixtures/test_patients.json
```

Or use them in your tests with:

```python
class YourTestCase(TestCase):
    fixtures = ['patients/fixtures/test_patients.json']
```

## Using Factories

The `PatientFactory` in `factories.py` can be used to generate test data:

```python
from patients.tests.factories import PatientFactory

# Create a single patient
patient = PatientFactory()

# Create multiple patients
patients = PatientFactory.create_batch(size=5)
```

## Test Coverage

To check test coverage, install the `coverage` package and run:

```bash
coverage run manage.py test patients
coverage report
```

For a more detailed HTML report:

```bash
coverage html
```

Then open `htmlcov/index.html` in your browser.
