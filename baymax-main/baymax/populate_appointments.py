#!/usr/bin/env python
import os
import sys
import django
from datetime import date, time, timedelta

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baymax.settings')
django.setup()

from baby.models import User
from appointments.models import Appointment

def create_test_patients():
    """Create test patients for appointments"""
    test_patients = [
        {
            'username': 'patient1',
            'email': 'patient1@test.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'password': 'patient123'
        },
        {
            'username': 'patient2',
            'email': 'patient2@test.com',
            'first_name': 'Jane',
            'last_name': 'Smith',
            'password': 'patient123'
        },
        {
            'username': 'testuser',
            'email': 'testuser@test.com',
            'first_name': 'Test',
            'last_name': 'User',
            'password': 'test123'
        },
        {
            'username': 'vedant',
            'email': 'vedant@test.com',
            'first_name': 'Vedant',
            'last_name': 'Patel',
            'password': 'vedant123'
        }
    ]
    
    created_patients = []
    for patient_data in test_patients:
        username = patient_data['username']
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(
                username=username,
                email=patient_data['email'],
                first_name=patient_data['first_name'],
                last_name=patient_data['last_name'],
                password=patient_data['password'],
                is_patient=True,
                is_doctor=False
            )
            created_patients.append(user)
            print(f"Created patient: {user.first_name} {user.last_name} ({user.username})")
        else:
            user = User.objects.get(username=username)
            created_patients.append(user)
            print(f"Patient {username} already exists")
    
    return created_patients

def populate_test_appointments():
    """Create test appointments"""
    
    # First create test patients
    patients = create_test_patients()
    
    # Get doctors
    doctors = User.objects.filter(is_doctor=True)
    if not doctors.exists():
        print("No doctors found! Please run populate_doctors.py first.")
        return
    
    # Sample appointment data
    today = date.today()
    appointments_data = [
        {
            'patient': 'patient1',
            'doctor': 'doctor_a',
            'date': today + timedelta(days=1),
            'time': time(10, 0),
            'symptoms': 'Chest pain and shortness of breath',
            'status': 'Pending'
        },
        {
            'patient': 'patient1',
            'doctor': 'doctor_b',
            'date': today + timedelta(days=3),
            'time': time(14, 30),
            'symptoms': 'Skin rash on arms',
            'status': 'Confirmed'
        },
        {
            'patient': 'patient1',
            'doctor': 'doctor_c',
            'date': today - timedelta(days=5),
            'time': time(9, 0),
            'symptoms': 'Regular checkup',
            'status': 'Completed'
        },
        {
            'patient': 'patient2',
            'doctor': 'doctor_d',
            'date': today + timedelta(days=2),
            'time': time(11, 0),
            'symptoms': 'Persistent cough',
            'status': 'Confirmed'
        },
        {
            'patient': 'testuser',
            'doctor': 'doctor_a',
            'date': today + timedelta(days=1),
            'time': time(15, 0),
            'symptoms': 'Heart palpitations',
            'status': 'Pending'
        },
        {
            'patient': 'testuser',
            'doctor': 'doctor_e',
            'date': today + timedelta(days=7),
            'time': time(13, 0),
            'symptoms': 'Blurry vision',
            'status': 'Confirmed'
        },
        {
            'patient': 'testuser',
            'doctor': 'doctor_c',
            'date': today - timedelta(days=10),
            'time': time(16, 0),
            'symptoms': 'Annual physical exam',
            'status': 'Completed'
        },
        # Appointments for vedant
        {
            'patient': 'vedant',
            'doctor': 'doctor_a',
            'date': today + timedelta(days=2),
            'time': time(11, 30),
            'symptoms': 'Chest pain and irregular heartbeat',
            'status': 'Confirmed'
        },
        {
            'patient': 'vedant',
            'doctor': 'doctor_c',
            'date': today + timedelta(days=5),
            'time': time(14, 0),
            'symptoms': 'General health checkup',
            'status': 'Pending'
        },
        {
            'patient': 'vedant',
            'doctor': 'doctor_b',
            'date': today - timedelta(days=3),
            'time': time(10, 30),
            'symptoms': 'Skin allergy consultation',
            'status': 'Completed'
        },
        {
            'patient': 'vedant',
            'doctor': 'doctor_e',
            'date': today + timedelta(days=10),
            'time': time(16, 30),
            'symptoms': 'Eye examination for vision problems',
            'status': 'Confirmed'
        }
    ]
    
    print("\nCreating test appointments...")
    
    created_count = 0
    for apt_data in appointments_data:
        try:
            # Get patient and doctor users
            patient = User.objects.get(username=apt_data['patient'])
            doctor = User.objects.get(username=apt_data['doctor'])
            
            # Check if appointment already exists
            existing = Appointment.objects.filter(
                patient=patient,
                doctor=doctor,
                date=apt_data['date'],
                time=apt_data['time']
            ).exists()
            
            if existing:
                print(f"Appointment for {patient.username} with {doctor.username} on {apt_data['date']} already exists")
                continue
            
            # Create appointment
            appointment = Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                date=apt_data['date'],
                time=apt_data['time'],
                symptoms=apt_data['symptoms'],
                status=apt_data['status']
            )
            
            created_count += 1
            print(f"Created appointment: {patient.username} → Dr. {doctor.first_name} {doctor.last_name} on {apt_data['date']} ({apt_data['status']})")
            
        except User.DoesNotExist as e:
            print(f"Error creating appointment: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    print(f"\nCreated {created_count} new appointments")
    print(f"Total appointments in database: {Appointment.objects.count()}")

def list_appointments():
    """List all appointments in the database"""
    appointments = Appointment.objects.all().order_by('date', 'time')
    
    if not appointments:
        print("No appointments found in the database.")
        return
    
    print(f"\nAll appointments ({appointments.count()}):")
    print("-" * 80)
    
    for apt in appointments:
        print(f"Patient: {apt.patient.username} ({apt.patient.first_name} {apt.patient.last_name})")
        print(f"Doctor: Dr. {apt.doctor.first_name} {apt.doctor.last_name}")
        print(f"Date: {apt.date} at {apt.time}")
        print(f"Status: {apt.status}")
        print(f"Symptoms: {apt.symptoms}")
        print("-" * 40)

if __name__ == '__main__':
    print("=== Baymax Appointments Database Manager ===\n")
    
    # First, list existing appointments
    list_appointments()
    
    # Ask user what they want to do
    choice = input("\nWhat would you like to do?\n1. Add test appointments\n2. Just list existing appointments\nEnter choice (1 or 2): ")
    
    if choice == '1':
        populate_test_appointments()
        print("\n" + "="*80)
        list_appointments()
    elif choice == '2':
        list_appointments()
    else:
        print("Invalid choice. Exiting.")