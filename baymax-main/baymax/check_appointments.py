#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baymax.settings')
django.setup()

from baby.models import User
from appointments.models import Appointment

def check_appointments():
    """Check all appointments and users in the database"""
    
    print("=== ALL USERS ===")
    users = User.objects.all()
    for user in users:
        print(f"Username: {user.username}, Name: {user.first_name} {user.last_name}, Is Patient: {getattr(user, 'is_patient', 'N/A')}")
    
    print("\n=== ALL APPOINTMENTS ===")
    appointments = Appointment.objects.all()
    
    if not appointments:
        print("No appointments found in database!")
        return
    
    for apt in appointments:
        print(f"ID: {apt.id}")
        print(f"Patient: {apt.patient.username} ({apt.patient.first_name} {apt.patient.last_name})")
        print(f"Doctor: {apt.doctor.username}")
        print(f"Date: {apt.date} at {apt.time}")
        print(f"Status: {apt.status}")
        print(f"Symptoms: {apt.symptoms}")
        print("-" * 40)
    
    print(f"\nTotal appointments: {appointments.count()}")
    
    # Check specifically for vedant
    print("\n=== VEDANT'S APPOINTMENTS ===")
    try:
        vedant_user = User.objects.get(username='vedant')
        vedant_appointments = Appointment.objects.filter(patient=vedant_user)
        print(f"Found {vedant_appointments.count()} appointments for vedant:")
        for apt in vedant_appointments:
            print(f"- {apt.doctor.username} on {apt.date} ({apt.status})")
    except User.DoesNotExist:
        print("User 'vedant' not found in database!")
    
    # Check for vikramaditya
    print("\n=== VIKRAMADITYA'S APPOINTMENTS ===")
    try:
        vikram_user = User.objects.get(username='vikramaditya')
        vikram_appointments = Appointment.objects.filter(patient=vikram_user)
        print(f"Found {vikram_appointments.count()} appointments for vikramaditya:")
        for apt in vikram_appointments:
            print(f"- {apt.doctor.username} on {apt.date} ({apt.status})")
    except User.DoesNotExist:
        print("User 'vikramaditya' not found in database!")

if __name__ == '__main__':
    check_appointments()