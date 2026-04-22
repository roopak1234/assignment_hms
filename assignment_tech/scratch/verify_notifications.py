import frappe
from assignment_tech.assignment_tech.notifications import send_appointment_reminders, send_weekly_patient_summary

def test():
    print("Testing Appointment Reminders...")
    try:
        send_appointment_reminders()
        print("✓ Appointment Reminders ran successfully")
    except Exception as e:
        print(f"✗ Appointment Reminders failed: {e}")

    print("\nTesting Weekly Summary...")
    try:
        send_weekly_patient_summary()
        print("✓ Weekly Summary ran successfully")
    except Exception as e:
        print(f"✗ Weekly Summary failed: {e}")

if __name__ == "__main__":
    test()
