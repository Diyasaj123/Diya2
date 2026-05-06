import os
import django
import datetime
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maternity.settings')
django.setup()

from feetal_app.models import Appointment, Doctor, Patient, AnalysisReport
from django.contrib.auth.models import User

def populate():
    print("Populating dashboard with rich data...")
    
    # Get Dr. John (admin@fetoscope.com)
    doctor = Doctor.objects.filter(user__username='admin@fetoscope.com').first()
    if not doctor:
        # Fallback to any doctor
        doctor = Doctor.objects.first()
    
    if not doctor:
        print("No doctor found. Please create a doctor profile first.")
        return

    print(f"Assigning data to: {doctor}")

    # 1. Create more patients if needed
    patient_names = [
        ("Sita", "Ram"), ("Geeta", "Kumari"), ("Sunita", "Devi"), 
        ("Kavita", "Singh"), ("Meera", "nambiar"), ("Ritu", "Verma"),
        ("Sangeeta", "Reddy"), ("Poonam", "Yadav"), ("Rekha", "Iyer")
    ]
    
    patients = []
    for first, last in patient_names:
        email = f"{first.lower()}.{last.lower()}@example.com"
        user, created = User.objects.get_or_create(
            username=email,
            defaults={'first_name': first, 'last_name': last, 'email': email}
        )
        if created:
            user.set_password('password123')
            user.save()
        
        patient, _ = Patient.objects.get_or_create(user=user, defaults={'phone': f"9{random.randint(100000000, 999999999)}"})
        patients.append(patient)

    print(f"Created/Verified {len(patients)} patients.")

    # 2. Add more diverse appointments for TODAY
    today = datetime.date.today()
    reasons = ['routine-checkup', 'prenatal-care', 'ultrasound', 'consultation', 'follow-up']
    statuses = ['pending', 'confirmed', 'completed']
    
    times = [
        (8, 0), (8, 30), (10, 30), (12, 0), (13, 0), (15, 30), (16, 0), (17, 30)
    ]
    
    for i, (h, m) in enumerate(times):
        p = random.choice(patients)
        Appointment.objects.create(
            doctor=doctor,
            patient=p,
            patient_name=f"{p.user.first_name} {p.user.last_name}",
            patient_email=p.user.email,
            patient_phone=p.phone,
            patient_age=random.randint(22, 38),
            appointment_date=today,
            appointment_time=datetime.time(h, m),
            reason=random.choice(reasons),
            status=random.choice(statuses),
            notes=f"Sample note for {p.user.first_name}'s visit."
        )

    # 3. Add some reports
    risk_levels = ["Low Risk", "Medium Risk", "High Risk"]
    for i in range(5):
        p = random.choice(patients)
        AnalysisReport.objects.create(
            patient_name=f"{p.user.first_name} {p.user.last_name}",
            patient_email=p.user.email,
            combined_risk_level=random.choice(risk_levels)
        )

    print("Success: Dashboard populated with rich data.")

if __name__ == "__main__":
    populate()
