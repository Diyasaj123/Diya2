import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maternity.settings')
django.setup()

from feetal_app.models import Appointment, Patient, Doctor

def purge_all_demo():
    print("Purging all demo and corrupted data...")
    
    # Names used in previous demo scripts
    demo_names = [
        "Aparna", "Sita", "Geeta", "Sunita", "Kavita", "Meera", 
        "Ritu", "Verma", "Sangeeta", "Reddy", "Poonam", "Yadav", 
        "Rekha", "Iyer", "Priya", "Patel", "Anjali", "Gupta", "Sharma"
    ]
    
    # 1. Purge corrupted (containing {{)
    corrupted = Appointment.objects.filter(patient_name__contains='{{')
    c_count = corrupted.count()
    corrupted.delete()
    print(f"Deleted {c_count} corrupted appointments.")
    
    # 2. Purge demo names
    d_count = 0
    for name in demo_names:
        deleted = Appointment.objects.filter(patient_name__icontains=name).delete()[0]
        d_count += deleted
    print(f"Deleted {d_count} demo appointments.")
    
    # 3. Purge demo patients (if they were created by me)
    # Most of my demo patients had @example.com emails
    demo_patients = Patient.objects.filter(user__email__endswith='@example.com')
    dp_count = demo_patients.count()
    # Delete associated users too
    for p in demo_patients:
        p.user.delete()
    print(f"Deleted {dp_count} demo patients and their users.")

    print(f"\nRemaining Appointments: {Appointment.objects.count()}")
    for a in Appointment.objects.all():
        print(f"ID: {a.id}, Name: {a.patient_name}, Email: {a.patient_email}")

if __name__ == "__main__":
    purge_all_demo()
