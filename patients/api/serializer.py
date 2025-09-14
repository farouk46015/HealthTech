from rest_framework.serializers import ModelSerializer, SerializerMethodField
from ..models import Patient


class PatientSerializer(ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'
    
    def to_representation(self, instance):
        # Get the default representation
        representation = super().to_representation(instance)
        
        # Replace sex and ethnic_background with their display values
        representation['sex'] = instance.get_sex_display()
        representation['ethnic_background'] = instance.get_ethnic_background_display()
        
        return representation
