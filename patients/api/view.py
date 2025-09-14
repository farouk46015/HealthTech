from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework.decorators import action
from rest_framework.response import Response

from patients.api.serializer import PatientSerializer
from patients.models import Patient


class PatientViewSet(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     mixins.RetrieveModelMixin,
                     mixins.DestroyModelMixin,
                     GenericViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    lookup_field = "patient_id"

    @action(detail=True, methods=["post"])
    def process(self, request, patient_id):
        patient = self.get_object()
        return Response({"message": "Patient processed successfully"})