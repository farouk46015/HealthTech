from django.core.management.base import BaseCommand, CommandError
from django.core.management import call_command
import os
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Loads patient fixture data into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Delete existing patients before loading fixtures',
        )

    def handle(self, *args, **options):
        fixture_path = 'patients/fixtures/test_patients.json'
        
        # Check if fixture file exists
        if not os.path.exists(fixture_path):
            raise CommandError(f'Fixture file not found: {fixture_path}')
        
        # If reset flag is provided, delete existing patients
        if options['reset']:
            self.stdout.write('Deleting existing patients...')
            from patients.models import Patient
            count = Patient.objects.count()
            Patient.objects.all().delete()
            self.stdout.write(self.style.SUCCESS(f'Deleted {count} existing patients'))
        
        # Load the fixture data
        self.stdout.write('Loading patient fixtures...')
        try:
            call_command('loaddata', fixture_path, verbosity=1)
            self.stdout.write(self.style.SUCCESS('Successfully loaded patient fixtures'))
        except Exception as e:
            raise CommandError(f'Failed to load fixtures: {str(e)}')
