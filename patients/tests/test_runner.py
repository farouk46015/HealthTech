from django.test.runner import DiscoverRunner


class PatientsTestRunner(DiscoverRunner):
    """Custom test runner for the patients app."""
    
    def setup_databases(self, **kwargs):
        """Set up databases for testing."""
        # Call the parent method to set up databases
        return super().setup_databases(**kwargs)
    
    def teardown_databases(self, old_config, **kwargs):
        """Tear down databases after testing."""
        # Call the parent method to tear down databases
        super().teardown_databases(old_config, **kwargs)
