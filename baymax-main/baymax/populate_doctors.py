#!/usr/bin/env python
import os
import sys
import django
from datetime import time

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baymax.settings')
django.setup()

from baby.models import User, DoctorProfile

def populate_doctors():
    """Populate the database with sample doctors"""
    
    # Sample doctor data
    doctors_data = [
        {
            'username': 'doctor_a',
            'email': 'doctora@hospital.com',
            'first_name': 'Doctor',
            'last_name': 'A',
            'specialization': 'Cardiology',
            'bio': 'Experienced cardiologist with 15+ years in heart disease treatment.',
            'available_days': 'Mon,Tue,Wed,Thu,Fri',
            'available_time_start': time(9, 0),
            'available_time_end': time(17, 0),
        },
        {
            'username': 'doctor_b',
            'email': 'doctorb@hospital.com',
            'first_name': 'Doctor',
            'last_name': 'B',
            'specialization': 'Dermatology',
            'bio': 'Specialist in skin conditions and cosmetic dermatology.',
            'available_days': 'Mon,Wed,Fri',
            'available_time_start': time(10, 0),
            'available_time_end': time(16, 0),
        },
        {
            'username': 'doctor_c',
            'email': 'doctorc@hospital.com',
            'first_name': 'Doctor',
            'last_name': 'C',
            'specialization': 'General Medicine',
            'bio': 'General practitioner with expertise in family medicine.',
            'available_days': 'Mon,Tue,Thu,Fri,Sat',
            'available_time_start': time(8, 0),
            'available_time_end': time(18, 0),
        },
        {
            'username': 'doctor_d',
            'email': 'doctord@hospital.com',
            'first_name': 'Doctor',
            'last_name': 'D',
            'specialization': 'Pulmonology',
            'bio': 'Lung specialist focusing on respiratory diseases and conditions.',
            'available_days': 'Tue,Wed,Thu',
            'available_time_start': time(9, 30),
            'available_time_end': time(17, 30),
        },
        {
            'username': 'doctor_e',
            'email': 'doctore@hospital.com',
            'first_name': 'Doctor',
            'last_name': 'E',
            'specialization': 'Ophthalmology',
            'bio': 'Eye care specialist with expertise in vision correction and eye surgery.',
            'available_days': 'Mon,Wed,Fri,Sat',
            'available_time_start': time(8, 30),
            'available_time_end': time(16, 30),
        },
        {
            'username': 'doctor_f',
            'email': 'doctorf@hospital.com',
            'first_name': 'Doctor',
            'last_name': 'Wilson',
            'specialization': 'Gastroenterology',
            'bio': 'Digestive system specialist with focus on stomach and intestinal health.',
            'available_days': 'Tue,Thu,Fri',
            'available_time_start': time(10, 30),
            'available_time_end': time(18, 30),
        }
    ]
    
    print("Starting to populate doctors...")
    
    for doctor_data in doctors_data:
        # Extract user data
        user_data = {
            'username': doctor_data['username'],
            'email': doctor_data['email'],
            'first_name': doctor_data['first_name'],
            'last_name': doctor_data['last_name'],
            'is_doctor': True,
            'is_patient': False,
        }
        
        # Extract doctor profile data
        profile_data = {
            'specialization': doctor_data['specialization'],
            'bio': doctor_data['bio'],
            'available_days': doctor_data['available_days'],
            'available_time_start': doctor_data['available_time_start'],
            'available_time_end': doctor_data['available_time_end'],
        }
        
        # Check if user already exists
        if User.objects.filter(username=user_data['username']).exists():
            print(f"Doctor {user_data['username']} already exists, skipping...")
            continue
            
        # Create user
        user = User.objects.create_user(
            password='doctor123',  # Default password
            **user_data
        )
        
        # Create doctor profile
        DoctorProfile.objects.create(user=user, **profile_data)
        
        print(f"Created doctor: Dr. {user.first_name} {user.last_name} ({user.username})")
    
    print("\nDoctor population completed!")
    print(f"Total doctors in database: {DoctorProfile.objects.count()}")

def list_existing_doctors():
    """List all existing doctors in the database"""
    doctors = DoctorProfile.objects.all()
    
    if not doctors:
        print("No doctors found in the database.")
        return
    
    print(f"\nExisting doctors ({doctors.count()}):")
    print("-" * 50)
    
    for doctor in doctors:
        user = doctor.user
        print(f"Dr. {user.first_name} {user.last_name}")
        print(f"  Username: {user.username}")
        print(f"  Email: {user.email}")
        print(f"  Specialization: {doctor.specialization}")
        print(f"  Available: {doctor.available_days}")
        print(f"  Time: {doctor.available_time_start} - {doctor.available_time_end}")
        print()

if __name__ == '__main__':
    print("=== Baymax Doctor Database Manager ===\n")
    
    # First, list existing doctors
    list_existing_doctors()
    
    # Ask user what they want to do
    choice = input("\nWhat would you like to do?\n1. Add sample doctors\n2. Just list existing doctors\nEnter choice (1 or 2): ")
    
    if choice == '1':
        populate_doctors()
        print("\n" + "="*50)
        list_existing_doctors()
    elif choice == '2':
        list_existing_doctors()
    else:
        print("Invalid choice. Exiting.")