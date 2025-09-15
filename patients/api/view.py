from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response


from requests.exceptions import RequestException
import logging

from patients.api.serializer import PatientSerializer
from patients.models import Patient
from utils.cache_manager import ProcessCacheManager
from utils.api_service import PatientProcessService
from utils.throttle import PatientProcessRateThrottle

logger = logging.getLogger(__name__)



class PatientViewSet(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     mixins.RetrieveModelMixin,
                     mixins.DestroyModelMixin,
                     GenericViewSet):
    queryset = Patient.objects.all().order_by('id')
    serializer_class = PatientSerializer
    lookup_field = "id"
    lookup_url_kwarg = "patient_id"

    @action(detail=True, methods=["post"], throttle_classes=[PatientProcessRateThrottle])
    def process(self, request, patient_id):
        """
        Process patient data by calling an external API and caching the results.
        
        This endpoint expects a POST request with weight and height data.
        It will first check the cache for existing results, and if not found,
        call the external API to process the data.
        
        This API endpoint has a rate limit of 100 API calls per minute.
        
        Request body format:
        {
            "weight": {
                "value": 70,
                "unit": "kg"
            },
            "height": {
                "value": 170,
                "unit": "cm"
            }
        }
        
        Response format:
        {
            "success": true,
            "patient": {
                "weight": {
                    "value": 70,
                    "unit": "kg"
                },
                "height": {
                    "value": 170,
                    "unit": "cm"
                }
            },
            "results": [
                {
                    "duration_30_m": "1",
                    "concentration": "10"
                }
            ]
        }
        """
        patient = self.get_object()
        
        # Validate request data
        try:
            weight_data = request.data.get('weight', {})
            height_data = request.data.get('height', {})
            
            weight_value = float(weight_data.get('value', patient.weight))
            height_value = float(height_data.get('value', patient.height))
            
            # Convert height from cm to m if needed
            if height_data.get('unit') == 'cm':
                height_value = height_value / 100
                
        except (ValueError, TypeError) as e:
            logger.error(f"Invalid request data: {str(e)}")
            return Response(
                {"error": "Invalid weight or height data"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check cache first
        cached_result = ProcessCacheManager.get_cached_result(
            patient_id=patient_id,
            weight=weight_value,
            height=height_value
        )
        
        if cached_result:
            logger.info(f"Returning cached result for patient {patient_id}")
            return Response(cached_result)
        
        # Call external API if not in cache
        try:
            result = PatientProcessService.process_patient(
                patient_id=patient_id,
                weight=weight_value,
                height=height_value
            )
            
            # Cache the result
            ProcessCacheManager.cache_result(
                patient_id=patient_id,
                weight=weight_value,
                height=height_value,
                result=result
            )
            
            return Response(result)
            
        except RequestException as e:
            logger.error(f"Error processing patient {patient_id}: {str(e)}")
            return Response(
                {"error": str(e)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return Response(
                {"error": "An unexpected error occurred"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
