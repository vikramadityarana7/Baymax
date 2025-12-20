from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model
from .models import DoctorProfile
from .serializers import (
    UserRegistrationSerializer,
    UserSerializer,
    DoctorRegistrationSerializer,
    PatientRegistrationSerializer,
    DoctorProfileSerializer,

)

User = get_user_model()

# 1. Suggest doctors by symptoms
class DoctorSuggestionView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        symptoms = request.query_params.get('symptoms', '').lower()

        # Enhanced symptom-to-specialization mapping
        symptom_specialization_map = {
            # Cardiology
            'chest pain': 'Cardiology',
            'heart': 'Cardiology',
            'cardiac': 'Cardiology',
            'palpitation': 'Cardiology',
            'heartbeat': 'Cardiology',
            'chest': 'Cardiology',
            
            # Pulmonology
            'cough': 'Pulmonology',
            'breathing': 'Pulmonology',
            'lung': 'Pulmonology',
            'asthma': 'Pulmonology',
            'shortness of breath': 'Pulmonology',
            'respiratory': 'Pulmonology',
            
            # Dermatology
            'skin': 'Dermatology',
            'rash': 'Dermatology',
            'acne': 'Dermatology',
            'eczema': 'Dermatology',
            'allergy': 'Dermatology',
            'itching': 'Dermatology',
            'dermatitis': 'Dermatology',
            
            # General Medicine
            'fever': 'General Medicine',
            'cold': 'General Medicine',
            'flu': 'General Medicine',
            'headache': 'General Medicine',
            'fatigue': 'General Medicine',
            'weakness': 'General Medicine',
            'general': 'General Medicine',
            'checkup': 'General Medicine',
            
            # Gastroenterology
            'stomach': 'Gastroenterology',
            'abdominal': 'Gastroenterology',
            'digestive': 'Gastroenterology',
            'nausea': 'Gastroenterology',
            'vomiting': 'Gastroenterology',
            'diarrhea': 'Gastroenterology',
            'constipation': 'Gastroenterology',
            'gastric': 'Gastroenterology',
            
            # Ophthalmology
            'eye': 'Ophthalmology',
            'vision': 'Ophthalmology',
            'sight': 'Ophthalmology',
            'blurry': 'Ophthalmology',
            'visual': 'Ophthalmology',
            'blind': 'Ophthalmology',
        }

        # Find matching specializations
        matching_specializations = []
        for keyword, spec in symptom_specialization_map.items():
            if keyword in symptoms:
                if spec not in matching_specializations:
                    matching_specializations.append(spec)

        # Get doctors based on matching specializations
        if matching_specializations:
            doctors = DoctorProfile.objects.filter(specialization__in=matching_specializations)
        else:
            # If no specific match, show General Medicine doctors first, then others
            doctors = DoctorProfile.objects.all().order_by(
                '-specialization__icontains=General Medicine'
            )

        # Limit to top 6 results for better UX
        doctors = doctors[:6]
        
        serializer = DoctorProfileSerializer(doctors, many=True)
        return Response(serializer.data)


# 2. Register Doctor
class DoctorRegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = DoctorRegistrationSerializer
    permission_classes = [AllowAny]


# 3. Register Patient
class PatientRegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = PatientRegistrationSerializer
    permission_classes = [AllowAny]


# 4. List all doctor profiles+
class DoctorListView(generics.ListAPIView):
    queryset = DoctorProfile.objects.all()
    serializer_class = DoctorProfileSerializer
    permission_classes = [AllowAny]


# 5. Book an appointment (open API)



# Optional: View logged-in user profile
class UserProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        return self.request.user


# 6. General Registration (if needed)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]
