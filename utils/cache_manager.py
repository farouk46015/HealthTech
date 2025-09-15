from django.core.cache import cache
from django.conf import settings
import json
import logging

logger = logging.getLogger(__name__)

class ProcessCacheManager:
    """
    Cache manager for the patient process endpoint.
    Handles caching of external API responses to avoid redundant calls.
    """
    
    # Cache timeout in seconds (default: 24 hours)
    CACHE_TIMEOUT = getattr(settings, 'PROCESS_CACHE_TIMEOUT', 24 * 60 * 60)
    
    @staticmethod
    def get_cache_key(patient_id, weight, height):
        """
        Generate a unique cache key based on patient ID and measurements.
        
        Args:
            patient_id: The ID of the patient
            weight: Weight value in kg
            height: Height value in m
            
        Returns:
            str: A unique cache key
        """
        return f"patient_process_{patient_id}_{weight}_{height}"
    
    @staticmethod
    def get_cached_result(patient_id, weight, height):
        """
        Get cached process result for a patient with specific measurements.
        
        Args:
            patient_id: The ID of the patient
            weight: Weight value in kg
            height: Height value in m
            
        Returns:
            dict or None: Cached result or None if not found
        """
        cache_key = ProcessCacheManager.get_cache_key(patient_id, weight, height)
        cached_data = cache.get(cache_key)
        
        if cached_data:
            logger.info(f"Cache hit for patient {patient_id} with weight={weight}, height={height}")
            return json.loads(cached_data)
        
        logger.info(f"Cache miss for patient {patient_id} with weight={weight}, height={height}")
        return None
    
    @staticmethod
    def cache_result(patient_id, weight, height, result):
        """
        Cache the process result for a patient with specific measurements.
        
        Args:
            patient_id: The ID of the patient
            weight: Weight value in kg
            height: Height value in m
            result: The result data to cache
            
        Returns:
            bool: True if caching was successful
        """
        cache_key = ProcessCacheManager.get_cache_key(patient_id, weight, height)
        
        try:
            # Store as JSON string to ensure serialization
            cache.set(cache_key, json.dumps(result), ProcessCacheManager.CACHE_TIMEOUT)
            logger.info(f"Cached result for patient {patient_id} with weight={weight}, height={height}")
            return True
        except Exception as e:
            logger.error(f"Error caching result: {str(e)}")
            return False
    
    @staticmethod
    def invalidate_cache(patient_id=None):
        """
        Invalidate cache for a specific patient or all patients.
        
        Args:
            patient_id: The ID of the patient, or None to invalidate all
            
        Returns:
            bool: True if invalidation was successful
        """
        if patient_id:
            # This is a simplified approach - in production you might want to use cache patterns/wildcards
            # Here we're just clearing the entire cache for simplicity
            cache.clear()
            logger.info(f"Invalidated cache for patient {patient_id}")
        else:
            cache.clear()
            logger.info("Invalidated all patient process caches")
        
        return True
