import frappe
from assignment_tech.assignment_tech.notifications import send_appointment_reminders, send_weekly_patient_summary
from frappe.utils import add_days, today

def run_tests():
    print("Setting up test data...")
    
    # 1. Ensure test Doctor exists
    if not frappe.db.exists("Doctor", "TEST-DOC"):
        doc = frappe.get_doc({
            "doctype": "Doctor",
            "name": "TEST-DOC",
            "first_name": "John",
            "last_name": "Tester",
            "email": "tester@example.com",
            "specialization": "Testing"
        })
        doc.insert(ignore_permissions=True)
        print("✓ Created Test Doctor")
    
    # 2. Ensure test Patient exists
    if not frappe.db.exists("Patient", "TEST-PAT"):
        pat = frappe.get_doc({
            "doctype": "Patient",
            "name": "TEST-PAT",
            "first_name": "Jane",
            "last_name": "Doe",
            "email": "danduroopak19@gmail.com", # Use a real-looking email for testing
            "gender": "Female"
        })
        pat.insert(ignore_permissions=True)
        print("✓ Created Test Patient")

    # 3. Create Appointment for tomorrow
    tomorrow = add_days(today(), 1)
    apt_name = "TEST-APT-REM"
    if not frappe.db.exists("Appointment", apt_name):
        apt = frappe.get_doc({
            "doctype": "Appointment",
            "name": apt_name,
            "patient": "TEST-PAT",
            "doctor": "TEST-DOC",
            "appointment_date": tomorrow,
            "appointment_time": "10:00:00",
            "status": "Scheduled"
        })
        apt.insert(ignore_permissions=True)
        print(f"✓ Created Test Appointment for {tomorrow}")

    # 4. Trigger Reminders
    print("\nRunning Appointment Reminders Task...")
    send_appointment_reminders()
    print("✓ Task completed")

    # 5. Trigger Weekly Summary
    print("\nRunning Weekly Summary Task...")
    send_weekly_patient_summary()
    print("✓ Task completed")

    # 6. Verify Email Queue
    emails = frappe.get_all("Email Queue", 
        fields=["name", "recipient", "subject"],
        order_by="creation desc",
        limit=5
    )
    
    print("\nRecent Emails in Queue:")
    for e in emails:
        print(f" - [{e.name}] {e.recipient}: {e.subject}")

if __name__ == "__main__":
    run_tests()
