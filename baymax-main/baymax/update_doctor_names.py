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

def update_doctor_names():
    """Update existing doctors' names, usernames, and emails to Doctor A, B, C, etc."""
    
    doctors = DoctorProfile.objects.all().order_by('id')
    
    if not doctors:
        print("No doctors found in the database.")
        return
    
    print(f"Found {doctors.count()} doctors. Updating names, usernames, and emails...")
    
    # Letters for naming
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P']
    
    for i, doctor in enumerate(doctors):
        if i < len(letters):
            letter = letters[i]
            user = doctor.user
            
            # Update user's first and last name
            user.first_name = 'Doctor'
            user.last_name = letter
            
            # Update username and email
            user.username = f'doctor_{letter.lower()}'
            user.email = f'doctor{letter.lower()}@hospital.com'
            
            user.save()
            
            print(f"Updated: Doctor {letter} (username: {user.username}, email: {user.email})")
        else:
            print(f"Skipping doctor {doctor.user.username} (no more letters available)")
    
    print("\nDoctor information updated successfully!")
    
    # List updated doctors
    print("\nUpdated doctors:")
    print("-" * 50)
    
    for doctor in DoctorProfile.objects.all():
        user = doctor.user
        print(f"Dr. {user.first_name} {user.last_name}")
        print(f"  Username: {user.username}")
        print(f"  Email: {user.email}")
        print(f"  Specialization: {doctor.specialization}")
        print()

if __name__ == '__main__':
    print("=== Updating Doctor Information ===\n")
    update_doctor_names()