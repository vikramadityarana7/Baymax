from rest_framework import serializers
from .models import Appointment
from django.contrib.auth import get_user_model

User = get_user_model()

class AppointmentSerializer(serializers.ModelSerializer):
    doctor = serializers.SlugRelatedField(slug_field='username', queryset=User.objects.filter(is_doctor=True))
    patient = serializers.SlugRelatedField(slug_field='username', queryset=User.objects.all(), allow_null=True, required=False)
    patient_name = serializers.CharField(write_only=True, required=False)
    
    # Read-only fields for display
    doctor_name = serializers.SerializerMethodField()
    patient_display = serializers.SerializerMethodField()

    class Meta:
        model = Appointment
        fields = ['id', 'doctor', 'doctor_name', 'patient', 'patient_name', 'patient_display', 'date', 'time', 'symptoms', 'status']
    
    def get_doctor_name(self, obj):
        return f"Dr. {obj.doctor.get_full_name() or obj.doctor.username}"
    
    def get_patient_display(self, obj):
        if obj.patient:
            return obj.patient.get_full_name() or obj.patient.username
        return "Guest Patient"
    
    def create(self, validated_data):
        patient_name = validated_data.pop('patient_name', None)
        
        # If patient_name is provided but no patient user, try to find or create a guest patient
        if patient_name and not validated_data.get('patient'):
            # For now, we'll create a simple patient user or use a default guest account
            # You might want to handle this differently in production
            guest_patient, created = User.objects.get_or_create(
                username=f"guest_{patient_name.lower().replace(' ', '_')}",
                defaults={
                    'first_name': patient_name.split()[0] if patient_name else 'Guest',
                    'last_name': ' '.join(patient_name.split()[1:]) if len(patient_name.split()) > 1 else '',
                    'is_patient': True,
                    'is_doctor': False,
                }
            )
            validated_data['patient'] = guest_patient
        
        return super().create(validated_data)
