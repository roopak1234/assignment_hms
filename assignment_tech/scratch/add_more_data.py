import frappe
from frappe.utils import today, add_days
import random

def load_more_sample_data():
    print("--- Inserting MORE sample data ---")
    
    # Predefined names and data
    first_names = ["Robert", "Linda", "William", "Elizabeth", "David", "Jennifer", "Richard", "Maria", "Joseph", "Susan"]
    last_names = ["Brown", "Davis", "Miller", "Wilson", "Moore", "Taylor", "Anderson", "Thomas", "Jackson", "White"]
    blood_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    specializations = ["Cardiology", "Neurology", "Pediatrics", "Orthopedics", "Dermatology"]
    diagnoses = ["Hypertension", "Migraine", "Viral Fever", "Fracture", "Skin Infection", "Asthma", "Gastritis", "Anemia"]
    tests = ["ECG", "MRI Brain", "Blood Sugar", "X-Ray", "Skin Scrape", "Chest X-Ray", "Endoscopy", "Hemoglobin"]

    # 1. Create More Doctors
    doctors = []
    for i in range(3):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        doc = frappe.get_doc({
            "doctype": "Doctor",
            "first_name": first_name,
            "last_name": last_name,
            "specialization": random.choice(specializations),
            "consultation_fee": random.choice([800, 1000, 1500, 2000]),
            "contact_details": f"555-020{i}",
            "email": f"{first_name.lower()}.{last_name.lower()}@example.com",
            "available_days": "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
            "available_from": "00:00:00",
            "available_to": "23:59:59"
        }).insert(ignore_permissions=True)
        doctors.append(doc)
    print(f"Added {len(doctors)} more Doctors")

    # 2. Create More Patients
    patients = []
    for i in range(5):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        doc = frappe.get_doc({
            "doctype": "Patient",
            "first_name": first_name,
            "last_name": last_name,
            "dob": f"{random.randint(1950, 2010)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
            "gender": random.choice(["Male", "Female"]),
            "contact_details": f"9876543{i:03d}",
            "email": f"{first_name.lower()}.{last_name.lower()}{i}@example.com",
            "blood_group": random.choice(blood_groups)
        }).insert(ignore_permissions=True)
        patients.append(doc)
    print(f"Added {len(patients)} more Patients")

    # Combine with existing ones if we want, but new ones are fine for new transactions
    all_doctors = frappe.get_all("Doctor", pluck="name")
    all_patients = frappe.get_all("Patient", pluck="name")

    # 3. Create Appointments, Treatments, Lab Tests & Invoices
    appointments = []
    for i in range(15):
        pat_name = random.choice(all_patients)
        doc_name = random.choice(all_doctors)
        doc_record = frappe.get_doc("Doctor", doc_name)
        
        day_offset = random.randint(-10, 10)
        app_date = add_days(today(), day_offset)
        
        status = "Completed" if day_offset < 0 else random.choice(["Scheduled", "In Consultation"])
        if day_offset == 0:
            status = random.choice(["Arrived", "In Consultation", "Completed"])

        appointment = frappe.get_doc({
            "doctype": "Appointment",
            "patient": pat_name,
            "doctor": doc_name,
            "appointment_date": app_date,
            "appointment_time": f"{random.randint(9, 17):02d}:{random.choice(['00', '15', '30', '45'])}:00",
            "status": status
        }).insert(ignore_permissions=True)
        appointments.append(appointment)

        # Create corresponding transactions if appt is somewhat fulfilled or past
        if status in ["Completed", "In Consultation"]:
            trt = frappe.get_doc({
                "doctype": "Treatment",
                "patient": pat_name,
                "doctor": doc_name,
                "appointment": appointment.name,
                "treatment_date": app_date,
                "diagnosis": random.choice(diagnoses),
                "prescription": f"Medicine {random.choice(['A', 'B', 'C'])} for {random.randint(3, 7)} days.",
                "notes": "Regular checkup findings.",
                "status": random.choice(["Pending", "Completed"])
            }).insert(ignore_permissions=True)

            inv_status = random.choice(["Paid", "Unpaid"])
            inv = frappe.get_doc({
                "doctype": "Medical Invoice",
                "patient": pat_name,
                "treatment": trt.name,
                "consultation_fee": doc_record.consultation_fee,
                "medicines_amount": random.randint(10, 100),
                "total_amount": doc_record.consultation_fee + random.randint(10, 100), # Not exact but fine for sample
                "status": inv_status
            }).insert(ignore_permissions=True)

            if random.random() > 0.5: # 50% chance of a lab test
                frappe.get_doc({
                    "doctype": "Lab Test",
                    "patient": pat_name,
                    "doctor": doc_name,
                    "test_name": random.choice(tests),
                    "test_date": app_date,
                    "results": "Within normal limits." if status == "Completed" else "",
                    "status": "Completed" if status == "Completed" else "Pending"
                }).insert(ignore_permissions=True)

    print(f"Added {len(appointments)} more Appointments, and related records.")

    frappe.db.commit()
    print("Successfully populated extra sample data.")

