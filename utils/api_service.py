import requests
import logging
from django.conf import settings
from requests.exceptions import RequestException, Timeout, ConnectionError
from urllib3.exceptions import MaxRetryError

logger = logging.getLogger(__name__)


class PatientProcessService:
    """
    Service for handling external API calls to process patient data.
    """

    # External API endpoint
    API_ENDPOINT = "https://coding-patient-api.vesynta.workers.dev/api/patients/{patient_id}/process"

    # Request timeout in seconds
    REQUEST_TIMEOUT = getattr(settings, 'API_REQUEST_TIMEOUT', 10)

    @staticmethod
    def process_patient(patient_id, weight, height):
        """
        Call the external API to process patient data.

        Args:
            patient_id: The ID of the patient
            weight: Weight value in kg
            height: Height value in m

        Returns:
            dict: The API response data

        Raises:
            RequestException: If the API call fails
        """
        url = PatientProcessService.API_ENDPOINT.format(patient_id=patient_id)

        # Prepare request payload
        payload = {
            "weight": {
                "value": weight,
                "unit": "kg"
            },
            "height": {
                "value": height,
                "unit": "m"
            }
        }

        logger.info(f"Calling external API for patient {patient_id} with weight={weight}, height={height}")

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=PatientProcessService.REQUEST_TIMEOUT
            )

            # Raise exception for HTTP errors
            response.raise_for_status()

            # Parse JSON response
            data = response.json()
            logger.info(f"Received successful response from external API for patient {patient_id}")

            return data

        except Timeout:
            logger.error(f"Timeout while calling external API for patient {patient_id}")
            raise RequestException("API request timed out")

        except ConnectionError as e:
            # Check if this is a MaxRetryError
            if "Max retries exceeded" in str(e):
                logger.error(f"Max retries exceeded while calling external API for patient {patient_id}")
                raise RequestException("Maximum connection attempts exceeded. The service may be unavailable.")
            else:
                logger.error(f"Connection error while calling external API for patient {patient_id}")
                raise RequestException("Could not connect to external API")

        except RequestException as e:
            logger.error(f"Error calling external API for patient {patient_id}: {str(e)}")
            # Check if this is a MaxRetryError
            if "Max retries exceeded" in str(e):
                raise RequestException("Maximum connection attempts exceeded. The service may be unavailable.")
            else:
                raise RequestException(f"API request failed: {str(e)}")

        except Exception as e:
            logger.error(f"Unexpected error processing patient {patient_id}: {str(e)}")
            raise RequestException(f"Unexpected error: {str(e)}")