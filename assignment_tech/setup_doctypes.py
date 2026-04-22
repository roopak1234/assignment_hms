import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def create_doctypes():
    doctypes_to_create = [
        {
            "doctype": "DocType",
            "name": "Patient",
            "module": "assignment_tech",
            "custom": 0,
            "naming_rule": "Expression",
            "autoname": "format:PAT-{YYYY}-{#}",
            "fields": [
                {"fieldname": "first_name", "label": "First Name", "fieldtype": "Data", "reqd": 1, "in_preview": 1},
                {"fieldname": "last_name", "label": "Last Name", "fieldtype": "Data"},
                {"fieldname": "profile_picture", "label": "Profile Picture", "fieldtype": "Attach Image"},
                {"fieldname": "dob", "label": "Date of Birth", "fieldtype": "Date"},
                {"fieldname": "gender", "label": "Gender", "fieldtype": "Select", "options": "Male\nFemale\nOther"},
                {"fieldname": "contact_details", "label": "Contact Number", "fieldtype": "Data"},
                {"fieldname": "email", "label": "Email", "fieldtype": "Data"},
                {"fieldname": "address", "label": "Address", "fieldtype": "Small Text"},
                {"fieldname": "blood_group", "label": "Blood Group", "fieldtype": "Select", "options": "A+\nA-\nB+\nB-\nAB+\nAB-\nO+\nO-"},
                {"fieldname": "medical_history", "label": "Medical History", "fieldtype": "Text"},
                {"fieldname": "treatment_history_summary", "label": "Treatment History Summary", "fieldtype": "Text", "read_only": 1},
                {"fieldname": "allergies", "label": "Allergies", "fieldtype": "Text"},
                {"fieldname": "emergency_contact", "label": "Emergency Contact Number", "fieldtype": "Data"}
            ],
            "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
        },
        {
            "doctype": "DocType",
            "name": "Doctor",
            "module": "assignment_tech",
            "custom": 0,
            "naming_rule": "Expression",
            "autoname": "format:DOC-{YYYY}-{#}",
            "fields": [
                {"fieldname": "first_name", "label": "First Name", "fieldtype": "Data", "reqd": 1},
                {"fieldname": "last_name", "label": "Last Name", "fieldtype": "Data"},
                {"fieldname": "signature_image", "label": "Signature Image", "fieldtype": "Attach Image"},
                {"fieldname": "specialization", "label": "Specialization", "fieldtype": "Data"},
                {"fieldname": "consultation_fee", "label": "Consultation Fee", "fieldtype": "Currency"},
                {"fieldname": "contact_details", "label": "Contact Number", "fieldtype": "Data"},
                {"fieldname": "email", "label": "Email", "fieldtype": "Data"},
                {"fieldname": "available_days", "label": "Available Days", "fieldtype": "Data", "description": "E.g. Monday, Wednesday, Friday"},
                {"fieldname": "available_from", "label": "Available From", "fieldtype": "Time"},
                {"fieldname": "available_to", "label": "Available To", "fieldtype": "Time"},
                {"fieldname": "biography", "label": "Biography", "fieldtype": "Text"}
            ],
            "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
        },
        {
            "doctype": "DocType",
            "name": "Appointment",
            "module": "assignment_tech",
            "custom": 0,
            "naming_rule": "Expression",
            "autoname": "format:APT-{YYYY}-{#}",
            "fields": [
                {"fieldname": "patient", "label": "Patient", "fieldtype": "Link", "options": "Patient", "reqd": 1},
                {"fieldname": "doctor", "label": "Doctor", "fieldtype": "Link", "options": "Doctor", "reqd": 1},
                {"fieldname": "appointment_date", "label": "Appointment Date", "fieldtype": "Date", "reqd": 1},
                {"fieldname": "appointment_time", "label": "Appointment Time", "fieldtype": "Time", "reqd": 1},
                {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nArrived\nIn Consultation\nCompleted\nCancelled", "default": "Scheduled"}
            ],
            "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
        },
        {
            "doctype": "DocType",
            "name": "Treatment",
            "module": "assignment_tech",
            "custom": 0,
            "naming_rule": "Expression",
            "autoname": "format:TRT-{YYYY}-{#}",
            "fields": [
                {"fieldname": "patient", "label": "Patient", "fieldtype": "Link", "options": "Patient", "reqd": 1},
                {"fieldname": "doctor", "label": "Doctor", "fieldtype": "Link", "options": "Doctor", "reqd": 1},
                {"fieldname": "appointment", "label": "Appointment", "fieldtype": "Link", "options": "Appointment"},
                {"fieldname": "treatment_date", "label": "Treatment Date", "fieldtype": "Date", "default": "Today", "reqd": 1},
                {"fieldname": "diagnosis", "label": "Diagnosis", "fieldtype": "Text", "reqd": 1},
                {"fieldname": "prescription", "label": "Prescription", "fieldtype": "Text"},
                {"fieldname": "notes", "label": "Treatment Notes", "fieldtype": "Text"},
                {"fieldname": "follow_up_date", "label": "Follow-up Date", "fieldtype": "Date"},
                {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Pending\nCompleted", "default": "Pending"}
            ],
            "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
        },
        {
            "doctype": "DocType",
            "name": "Medical Invoice",
            "module": "assignment_tech",
            "custom": 0,
            "naming_rule": "Expression",
            "autoname": "format:INV-{YYYY}-{#}",
            "fields": [
                {"fieldname": "patient", "label": "Patient", "fieldtype": "Link", "options": "Patient", "reqd": 1},
                {"fieldname": "treatment", "label": "Treatment", "fieldtype": "Link", "options": "Treatment"},
                {"fieldname": "consultation_fee", "label": "Consultation Fee", "fieldtype": "Currency"},
                {"fieldname": "medicines_amount", "label": "Medicines Amount", "fieldtype": "Currency"},
                {"fieldname": "total_amount", "label": "Total Amount", "fieldtype": "Currency"},
                {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Unpaid\nPaid", "default": "Unpaid"}
            ],
            "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
        },
        {
            "doctype": "DocType",
            "name": "Lab Test",
            "module": "assignment_tech",
            "custom": 0,
            "naming_rule": "Expression",
            "autoname": "format:LAB-{YYYY}-{#}",
            "fields": [
                {"fieldname": "patient", "label": "Patient", "fieldtype": "Link", "options": "Patient", "reqd": 1},
                {"fieldname": "doctor", "label": "Doctor", "fieldtype": "Link", "options": "Doctor", "reqd": 1},
                {"fieldname": "test_name", "label": "Test Name", "fieldtype": "Data", "reqd": 1},
                {"fieldname": "test_date", "label": "Test Date", "fieldtype": "Date", "default": "Today", "reqd": 1},
                {"fieldname": "results", "label": "Results", "fieldtype": "Text"},
                {"fieldname": "attachment", "label": "Attachment", "fieldtype": "Attach"},
                {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Pending\nCompleted", "default": "Pending"}
            ],
            "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
        }
    ]

    for dt in doctypes_to_create:
        if not frappe.db.exists("DocType", dt["name"]):
            print(f"Creating DocType: {dt['name']}")
            doc = frappe.get_doc(dt)
            doc.insert(ignore_permissions=True)
            print(f"Created {dt['name']}")
        else:
            print(f"DocType {dt['name']} already exists.")
            # We can optionally update if needed, but for now just skip.
    frappe.db.commit()
    print("All DocTypes setup complete.")
