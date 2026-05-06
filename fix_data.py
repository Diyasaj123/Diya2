import os
import django
import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maternity.settings')
django.setup()

from feetal_app.models import Appointment, Doctor, Patient
from django.contrib.auth.models import User

def fix_data():
    print("Purging corrupted appointments...")
    # Delete appointments containing template tags
    corrupted = Appointment.objects.filter(patient_name__contains='{{')
    count = corrupted.count()
    corrupted.delete()
    print(f"Deleted {count} corrupted records.")

    # Get a doctor and a patient for new records
    doctor = Doctor.objects.first()
    if not doctor:
        print("No doctor found. Creating a test doctor...")
        user = User.objects.create_user(username='testdoctor', email='doctor@example.com', password='password123', first_name='John', last_name='Doe')
        user.is_staff = True
        user.save()
        doctor = Doctor.objects.create(user=user, phone='1234567890', specialization='obgyn')

    print(f"Using doctor: {doctor}")

    # Create healthy records
    today = datetime.date.today()
    
    # 1. Aparna (Routine Checkup)
    Appointment.objects.create(
        doctor=doctor,
        patient_name="Aparna Sharma",
        patient_email="aparna.s@example.com",
        patient_phone="9876543210",
        patient_age=28,
        appointment_date=today,
        appointment_time=datetime.time(9, 30),
        reason="routine-checkup",
        status="confirmed",
        notes="Standard prenatal checkup."
    )

    # 2. Priya (Ultrasound)
    Appointment.objects.create(
        doctor=doctor,
        patient_name="Priya Patel",
        patient_email="priya.p@example.com",
        patient_phone="9988776655",
        patient_age=32,
        appointment_date=today,
        appointment_time=datetime.time(11, 0),
        reason="ultrasound",
        status="pending",
        notes="Growth scan requested."
    )

    # 3. Anjali (Follow-up)
    Appointment.objects.create(
        doctor=doctor,
        patient_name="Anjali Gupta",
        patient_email="anjali.g@example.com",
        patient_phone="9123456789",
        patient_age=25,
        appointment_date=today,
        appointment_time=datetime.time(14, 0),
        reason="follow-up",
        status="completed",
        notes="Follow-up after blood tests."
    )

    print("Success: New test data created.")

if __name__ == "__main__":
    fix_data()
