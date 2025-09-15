from rest_framework.throttling import UserRateThrottle, AnonRateThrottle

class PatientProcessRateThrottle(UserRateThrottle):
    """
    Throttle class for the patient process endpoint.
    Limits to 100 requests per minute.
    """
    rate = '100/minute'
    scope = 'patient_process'