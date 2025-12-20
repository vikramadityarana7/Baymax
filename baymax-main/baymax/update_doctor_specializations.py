#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baymax.settings')
django.setup()

from baby.models import User, DoctorProfile

def update_doctor_specializations():
    """Update existing doctors with proper specializations"""
    
    # Define the specializations for each doctor
    specializations = {
        'doctor_a': 'Cardiology',
        'doctor_b': 'Dermatology', 
        'doctor_c': 'General Medicine',
        'doctor_d': 'Pulmonology',
        'doctor_e': 'Ophthalmology',
        'doctor_f': 'Gastroenterology'
    }
    
    print("Updating doctor specializations...")
    
    for username, specialization in specializations.items():
        try:
            # Get the user
            user = User.objects.get(username=username)
            
            # Get the doctor profile
            doctor_profile = DoctorProfile.objects.get(user=user)
            
            # Update specialization
            old_spec = doctor_profile.specialization
            doctor_profile.specialization = specialization
            doctor_profile.save()
            
            print(f"Updated Dr. {user.first_name} {user.last_name}: {old_spec} → {specialization}")
            
        except User.DoesNotExist:
            print(f"User {username} not found")
        except DoctorProfile.DoesNotExist:
            print(f"Doctor profile for {username} not found")
    
    print("\nSpecialization update completed!")
    
    # List updated doctors
    print("\nUpdated doctor specializations:")
    print("-" * 50)
    
    doctors = DoctorProfile.objects.all().order_by('user__username')
    for doctor in doctors:
        user = doctor.user
        print(f"Dr. {user.first_name} {user.last_name} ({user.username}): {doctor.specialization}")

if __name__ == '__main__':
    update_doctor_specializations()