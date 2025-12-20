#!/usr/bin/env python
import os
import sys
import django
import requests

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baymax.settings')
django.setup()

def test_ai_suggestions():
    """Test the AI suggestions API endpoint"""
    
    base_url = "http://127.0.0.1:8000/api/users/suggest-doctors/"
    
    test_symptoms = [
        "chest pain",
        "fever and cold", 
        "skin rash",
        "stomach pain",
        "cough and breathing problems",
        "eye problems",
        "general checkup"
    ]
    
    print("=== Testing AI Doctor Suggestions API ===\n")
    
    for symptom in test_symptoms:
        print(f"Testing symptom: '{symptom}'")
        try:
            response = requests.get(base_url, params={'symptoms': symptom})
            
            if response.status_code == 200:
                doctors = response.json()
                print(f"✅ Found {len(doctors)} doctors")
                
                for doctor in doctors[:2]:  # Show first 2 doctors
                    print(f"   - Dr. {doctor['username']} ({doctor['specialization']})")
                
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("❌ Connection Error: Make sure Django server is running on http://127.0.0.1:8000")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 50)

if __name__ == '__main__':
    test_ai_suggestions()