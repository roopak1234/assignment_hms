import frappe


TEST_RECORDS = {
    "Doctor": ["DOC-2026-77"],
    "Patient": ["PAT-2026-78", "PAT-2026-79"],
    "Appointment": ["APT-2026-80", "APT-2026-81"],
    "Treatment": ["TRT-2026-83"],
    "Medical Invoice": ["INV-2026-84"],
}


def run():
    deleted = {
        "Email Queue": [],
        "Medical Invoice": [],
        "Treatment": [],
        "Appointment": [],
        "Patient": [],
        "Doctor": [],
    }

    appointment_names = TEST_RECORDS["Appointment"]

    email_rows = frappe.get_all(
        "Email Queue",
        filters={
            "reference_doctype": "Appointment",
            "reference_name": ["in", appointment_names],
        },
        fields=["name"],
        limit=100,
    )
    for row in email_rows:
        doc = frappe.get_doc("Email Queue", row.name)
        doc.delete(ignore_permissions=True, force=True)
        deleted["Email Queue"].append(row.name)

    for doctype in ["Medical Invoice", "Treatment", "Appointment", "Patient", "Doctor"]:
        for name in TEST_RECORDS[doctype]:
            if frappe.db.exists(doctype, name):
                doc = frappe.get_doc(doctype, name)
                doc.delete(ignore_permissions=True, force=True)
                deleted[doctype].append(name)

    frappe.db.commit()
    return deleted
