import frappe
from frappe.utils import today, add_days

def clear_and_load_sample_data():
    doctypes_to_clear = [
        "Appointment",
        "Medical Invoice",
        "Treatment",
        "Lab Test",
        "Patient",
        "Doctor"
    ]

    print("--- Deleting existing data ---")
    for doctype in doctypes_to_clear:
        records = frappe.get_all(doctype, pluck="name")
        for record in records:
            frappe.delete_doc(doctype, record, ignore_permissions=True, force=1)
        print(f"Cleared {len(records)} records from {doctype}")

    print("\n--- Inserting sample data ---")
    
    # 1. Create Doctors
    doctor_1 = frappe.get_doc({
        "doctype": "Doctor",
        "first_name": "Gregory",
        "last_name": "House",
        "specialization": "Diagnostic Medicine",
        "consultation_fee": 1500,
        "contact_details": "555-0101",
        "email": "house@example.com",
        "available_days": "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
        "available_from": "00:00:00",
        "available_to": "23:59:59",
        "biography": "Brilliant but unconventional diagnostician."
    }).insert(ignore_permissions=True)

    doctor_2 = frappe.get_doc({
        "doctype": "Doctor",
        "first_name": "Allison",
        "last_name": "Cameron",
        "specialization": "Immunology",
        "consultation_fee": 1200,
        "contact_details": "555-0102",
        "email": "cameron@example.com",
        "available_days": "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
        "available_from": "00:00:00",
        "available_to": "23:59:59"
    }).insert(ignore_permissions=True)
    print("Created Doctors")

    # 2. Create Patients
    patient_1 = frappe.get_doc({
        "doctype": "Patient",
        "first_name": "John",
        "last_name": "Doe",
        "dob": "1980-05-15",
        "gender": "Male",
        "contact_details": "1234567890",
        "email": "john.doe@example.com",
        "blood_group": "O+",
        "medical_history": "No major prior medical history.",
        "allergies": "Peanuts",
        "emergency_contact": "0987654321"
    }).insert(ignore_permissions=True)

    patient_2 = frappe.get_doc({
        "doctype": "Patient",
        "first_name": "Jane",
        "last_name": "Smith",
        "dob": "1992-11-20",
        "gender": "Female",
        "contact_details": "2223334444",
        "email": "jane.smith@example.com",
        "blood_group": "A-",
        "allergies": "Dust"
    }).insert(ignore_permissions=True)
    print("Created Patients")

    # 3. Create Appointments
    appointment_1 = frappe.get_doc({
        "doctype": "Appointment",
        "patient": patient_1.name,
        "doctor": doctor_1.name,
        "appointment_date": today(),
        "appointment_time": "10:00:00",
        "status": "In Consultation"
    }).insert(ignore_permissions=True)

    appointment_2 = frappe.get_doc({
        "doctype": "Appointment",
        "patient": patient_2.name,
        "doctor": doctor_2.name,
        "appointment_date": add_days(today(), 1),
        "appointment_time": "14:30:00",
        "status": "Scheduled"
    }).insert(ignore_permissions=True)

    appointment_3 = frappe.get_doc({
        "doctype": "Appointment",
        "patient": patient_1.name,
        "doctor": doctor_2.name,
        "appointment_date": add_days(today(), -2),
        "appointment_time": "11:00:00",
        "status": "Completed"
    }).insert(ignore_permissions=True)
    print("Created Appointments")

    # 4. Create Treatments
    treatment_1 = frappe.get_doc({
        "doctype": "Treatment",
        "patient": patient_1.name,
        "doctor": doctor_1.name,
        "appointment": appointment_1.name,
        "treatment_date": today(),
        "diagnosis": "Common Cold",
        "prescription": "Paracetamol 500mg, twice a day for 3 days",
        "notes": "Advised rest and fluid intake.",
        "status": "Completed"
    }).insert(ignore_permissions=True)

    treatment_2 = frappe.get_doc({
        "doctype": "Treatment",
        "patient": patient_1.name,
        "doctor": doctor_2.name,
        "appointment": appointment_3.name,
        "treatment_date": add_days(today(), -2),
        "diagnosis": "Mild Allergic Reaction",
        "prescription": "Antihistamines 10mg once a day",
        "notes": "Patient stable. Follow up if symptoms persist.",
        "status": "Pending"
    }).insert(ignore_permissions=True)
    print("Created Treatments")

    # 5. Create Lab Tests
    lab_test_1 = frappe.get_doc({
        "doctype": "Lab Test",
        "patient": patient_1.name,
        "doctor": doctor_1.name,
        "test_name": "Complete Blood Count",
        "test_date": today(),
        "status": "Pending"
    }).insert(ignore_permissions=True)

    lab_test_2 = frappe.get_doc({
        "doctype": "Lab Test",
        "patient": patient_1.name,
        "doctor": doctor_2.name,
        "test_name": "Allergy Panel",
        "test_date": add_days(today(), -2),
        "results": "Positive to Peanuts. Mild reaction to Dust.",
        "status": "Completed"
    }).insert(ignore_permissions=True)
    print("Created Lab Tests")

    # 6. Create Medical Invoices
    invoice_1 = frappe.get_doc({
        "doctype": "Medical Invoice",
        "patient": patient_1.name,
        "treatment": treatment_1.name,
        "consultation_fee": doctor_1.consultation_fee,
        "medicines_amount": 50,
        "total_amount": doctor_1.consultation_fee + 50,
        "status": "Unpaid"
    }).insert(ignore_permissions=True)

    invoice_2 = frappe.get_doc({
        "doctype": "Medical Invoice",
        "patient": patient_1.name,
        "treatment": treatment_2.name,
        "consultation_fee": doctor_2.consultation_fee,
        "medicines_amount": 100,
        "total_amount": doctor_2.consultation_fee + 100,
        "status": "Paid"
    }).insert(ignore_permissions=True)
    print("Created Medical Invoices")

    frappe.db.commit()
    print("Successfully populated all sample data.")
