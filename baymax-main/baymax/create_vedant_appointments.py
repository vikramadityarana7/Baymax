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

def create_vedant_appointments():
    """Create appointments specifically for vedant"""
    
    # Create or get vedant user
    vedant, created = User.objects.get_or_create(
        username='vedant',
        defaults={
            'email': 'vedant@test.com',
            'first_name': 'Vedant',
            'last_name': 'Patel',
            'is_patient': True,
            'is_doctor': False,
        }
    )
    
    if created:
        vedant.set_password('vedant123')
        vedant.save()
        print(f"Created user: {vedant.username}")
    else:
        print(f"User {vedant.username} already exists")
    
    # Get doctors
    doctors = User.objects.filter(is_doctor=True)
    if not doctors.exists():
        print("No doctors found! Please run populate_doctors.py first.")
        return
    
    # Create appointments for vedant
    today = date.today()
    appointments_data = [
        {
            'doctor_username': 'doctor_a',
            'date': today + timedelta(days=2),
            'time': time(11, 30),
            'symptoms': 'Chest pain and irregular heartbeat',
            'status': 'Confirmed'
        },
        {
            'doctor_username': 'doctor_c',
            'date': today + timedelta(days=5),
            'time': time(14, 0),
            'symptoms': 'General health checkup',
            'status': 'Pending'
        },
        {
            'doctor_username': 'doctor_b',
            'date': today - timedelta(days=3),
            'time': time(10, 30),
            'symptoms': 'Skin allergy consultation',
            'status': 'Completed'
        },
        {
            'doctor_username': 'doctor_e',
            'date': today + timedelta(days=10),
            'time': time(16, 30),
            'symptoms': 'Eye examination for vision problems',
            'status': 'Confirmed'
        }
    ]
    
    created_count = 0
    for apt_data in appointments_data:
        try:
            doctor = User.objects.get(username=apt_data['doctor_username'])
            
            # Check if appointment already exists
            existing = Appointment.objects.filter(
                patient=vedant,
                doctor=doctor,
                date=apt_data['date'],
                time=apt_data['time']
            ).exists()
            
            if existing:
                print(f"Appointment with {doctor.username} on {apt_data['date']} already exists")
                continue
            
            # Create appointment
            appointment = Appointment.objects.create(
                patient=vedant,
                doctor=doctor,
                date=apt_data['date'],
                time=apt_data['time'],
                symptoms=apt_data['symptoms'],
                status=apt_data['status']
            )
            
            created_count += 1
            print(f"Created appointment: vedant → Dr. {doctor.first_name} {doctor.last_name} on {apt_data['date']} ({apt_data['status']})")
            
        except User.DoesNotExist:
            print(f"Doctor {apt_data['doctor_username']} not found!")
        except Exception as e:
            print(f"Error creating appointment: {e}")
    
    print(f"\nCreated {created_count} new appointments for vedant")
    
    # Verify appointments were created
    vedant_appointments = Appointment.objects.filter(patient=vedant)
    print(f"Total appointments for vedant: {vedant_appointments.count()}")
    
    for apt in vedant_appointments:
        print(f"- {apt.doctor.username} on {apt.date} at {apt.time} ({apt.status})")

if __name__ == '__main__':
    create_vedant_appointments()