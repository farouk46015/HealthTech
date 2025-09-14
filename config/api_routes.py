from django.conf import settings

from rest_framework.routers import DefaultRouter, SimpleRouter


from patients.api.view import PatientViewSet

if settings.DEBUG:
    router = DefaultRouter()
else:
    router = SimpleRouter()

router.register("patients", PatientViewSet)