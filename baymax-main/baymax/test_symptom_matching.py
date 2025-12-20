#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baymax.settings')
django.setup()

from baby.models import DoctorProfile

def test_symptom_matching():
    """Test symptom matching logic"""
    
    # Test cases with different symptoms
    test_cases = [
        "chest pain",
        "skin rash", 
        "cough and breathing problems",
        "stomach pain",
        "eye problems",
        "fever and headache"
    ]
    
    # Symptom-to-specialization mapping (same as in views.py)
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
    
    print("=== Testing Symptom Matching ===\n")
    
    for symptoms in test_cases:
        print(f"Testing symptoms: '{symptoms}'")
        symptoms_lower = symptoms.lower()
        
        # Find matching specializations
        matching_specializations = []
        for keyword, spec in symptom_specialization_map.items():
            if keyword in symptoms_lower:
                if spec not in matching_specializations:
                    matching_specializations.append(spec)
        
        print(f"Matched specializations: {matching_specializations}")
        
        # Get doctors based on matching specializations
        if matching_specializations:
            doctors = DoctorProfile.objects.filter(specialization__in=matching_specializations)
        else:
            doctors = DoctorProfile.objects.all().order_by('specialization')
        
        print(f"Recommended doctors:")
        for doctor in doctors:
            print(f"  - Dr. {doctor.user.first_name} {doctor.user.last_name} ({doctor.specialization})")
        
        print("-" * 50)

if __name__ == '__main__':
    test_symptom_matching()