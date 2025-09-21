from rest_framework import serializers
from .models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    specialization_display = serializers.CharField(source='get_specialization_display', read_only=True)

    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

    def validate_license_number(self, value):
        instance = getattr(self, 'instance', None)
        if Doctor.objects.exclude(pk=instance.pk if instance else None).filter(license_number=value).exists():
            raise serializers.ValidationError("Doctor with this license number already exists")
        return value

    def validate_email(self, value):
        instance = getattr(self, 'instance', None)
        if Doctor.objects.exclude(pk=instance.pk if instance else None).filter(email=value).exists():
            raise serializers.ValidationError("Doctor with this email already exists")
        return value

