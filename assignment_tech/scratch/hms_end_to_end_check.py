import frappe
from frappe.utils import add_days, now_datetime, today

from assignment_tech.assignment_tech import api
from assignment_tech.assignment_tech.notifications import (
    send_appointment_reminders,
    send_weekly_patient_summary,
)


def _status(ok, details=None, error=None):
    return {
        "ok": bool(ok),
        "details": details,
        "error": str(error) if error else None,
    }


def _doc_exists(doctype, name):
    return frappe.db.exists(doctype, name)


def _latest_email(reference_doctype=None, reference_name=None, subject_like=None, limit=5):
    filters = {}
    if reference_doctype:
        filters["reference_doctype"] = reference_doctype
    if reference_name:
        filters["reference_name"] = reference_name

    rows = frappe.get_all(
        "Email Queue",
        filters=filters,
        fields=["name", "status", "creation", "sender", "message_id"],
        order_by="creation desc",
        limit=limit,
    )
    if subject_like:
        return rows
    return rows


def run():
    timestamp = now_datetime().strftime("%Y%m%d%H%M%S")
    suffix = timestamp[-6:]
    current_day = frappe.utils.getdate(today()).strftime("%A")
    tomorrow = add_days(today(), 1)
    tomorrow_day = frappe.utils.getdate(tomorrow).strftime("%A")
    available_days = f"{current_day}, {tomorrow_day}"

    doctor_name = f"DOC-E2E-{suffix}"
    patient_name = f"PAT-E2E-{suffix}"
    conflict_patient_name = f"PAT-E2E-CONFLICT-{suffix}"
    primary_email = "droopakreddy@gmail.com"

    results = {
        "created": {},
        "checks": {},
    }

    try:
        doctor = frappe.get_doc(
            {
                "doctype": "Doctor",
                "first_name": "E2E",
                "last_name": f"Doctor{suffix}",
                "specialization": "General Medicine",
                "contact_details": "9999999999",
                "email": f"doctor.{suffix}@example.com",
                "available_days": available_days,
                "available_from": "09:00:00",
                "available_to": "17:00:00",
                "consultation_fee": 750,
            }
        )
        doctor.insert(ignore_permissions=True)
        doctor_name = doctor.name
        results["created"]["doctor"] = doctor_name
    except Exception as e:
        results["checks"]["doctor_create"] = _status(False, error=e)
        return results

    try:
        patient = frappe.get_doc(
            {
                "doctype": "Patient",
                "first_name": "E2E",
                "last_name": f"Patient{suffix}",
                "gender": "Male",
                "contact_details": "8888888888",
                "email": primary_email,
                "blood_group": "O+",
                "medical_history": "Seasonal allergies",
                "allergies": "Dust",
                "emergency_contact": "7777777777",
            }
        )
        patient.insert(ignore_permissions=True)
        patient_name = patient.name
        results["created"]["patient"] = patient_name
        results["checks"]["patient_create"] = _status(True, {"name": patient_name})
    except Exception as e:
        results["checks"]["patient_create"] = _status(False, error=e)
        return results

    try:
        conflict_patient = frappe.get_doc(
            {
                "doctype": "Patient",
                "first_name": "Conflict",
                "last_name": f"Patient{suffix}",
                "gender": "Female",
                "contact_details": "6666666666",
                "email": f"conflict.{suffix}@example.com",
                "blood_group": "A+",
            }
        )
        conflict_patient.insert(ignore_permissions=True)
        conflict_patient_name = conflict_patient.name
        results["created"]["conflict_patient"] = conflict_patient_name
    except Exception as e:
        results["checks"]["conflict_patient_create"] = _status(False, error=e)
        return results

    appointment = None
    reminder_appointment = None
    try:
        appointment = frappe.get_doc(
            {
                "doctype": "Appointment",
                "patient": patient_name,
                "doctor": doctor_name,
                "appointment_date": today(),
                "appointment_time": "10:00:00",
                "status": "Scheduled",
            }
        )
        appointment.insert(ignore_permissions=True)
        results["created"]["appointment"] = appointment.name
        results["checks"]["appointment_create"] = _status(
            True,
            {"name": appointment.name, "status": appointment.status},
        )
    except Exception as e:
        results["checks"]["appointment_create"] = _status(False, error=e)
        return results

    try:
        reminder_appointment = frappe.get_doc(
            {
                "doctype": "Appointment",
                "patient": patient_name,
                "doctor": doctor_name,
                "appointment_date": tomorrow,
                "appointment_time": "11:00:00",
                "status": "Scheduled",
            }
        )
        reminder_appointment.insert(ignore_permissions=True)
        results["created"]["reminder_appointment"] = reminder_appointment.name
        results["checks"]["reminder_appointment_create"] = _status(
            True,
            {"name": reminder_appointment.name, "date": tomorrow},
        )
    except Exception as e:
        results["checks"]["reminder_appointment_create"] = _status(False, error=e)

    try:
        conflict = frappe.get_doc(
            {
                "doctype": "Appointment",
                "patient": conflict_patient_name,
                "doctor": doctor_name,
                "appointment_date": today(),
                "appointment_time": "10:00:00",
                "status": "Scheduled",
            }
        )
        conflict.insert(ignore_permissions=True)
        results["checks"]["appointment_conflict_validation"] = _status(
            False,
            error="Conflict appointment unexpectedly inserted",
        )
    except Exception as e:
        results["checks"]["appointment_conflict_validation"] = _status(
            "already has an appointment" in str(e).lower(),
            error=e,
        )

    try:
        appointment.reload()
        transitions = []
        for _ in range(3):
            transitions.append(appointment.advance_status())
            appointment.reload()
        results["checks"]["appointment_status_progression"] = _status(
            appointment.status == "Completed",
            {"final_status": appointment.status, "transitions": transitions},
        )
    except Exception as e:
        results["checks"]["appointment_status_progression"] = _status(False, error=e)

    try:
        treatment = frappe.get_doc(
            {
                "doctype": "Treatment",
                "patient": patient_name,
                "doctor": doctor_name,
                "appointment": appointment.name,
                "treatment_date": today(),
                "diagnosis": f"E2E diagnosis {suffix}",
                "prescription": "Paracetamol 500mg",
                "notes": "Rest and hydration",
                "follow_up_date": add_days(today(), 7),
                "status": "Completed",
            }
        )
        treatment.insert(ignore_permissions=True)
        results["created"]["treatment"] = treatment.name
        results["checks"]["treatment_create"] = _status(True, {"name": treatment.name})
    except Exception as e:
        results["checks"]["treatment_create"] = _status(False, error=e)
        return results

    try:
        appointment.reload()
        patient_doc = frappe.get_doc("Patient", patient_name)
        invoice_name = frappe.db.get_value("Medical Invoice", {"treatment": results["created"]["treatment"]}, "name")
        invoice = frappe.get_doc("Medical Invoice", invoice_name) if invoice_name else None

        results["created"]["invoice"] = invoice_name
        results["checks"]["treatment_side_effects"] = _status(
            bool(invoice_name)
            and appointment.status == "Completed"
            and bool(patient_doc.treatment_history_summary),
            {
                "appointment_status": appointment.status,
                "invoice": invoice_name,
                "invoice_status": invoice.status if invoice else None,
                "treatment_history_summary": patient_doc.treatment_history_summary,
            },
        )
    except Exception as e:
        results["checks"]["treatment_side_effects"] = _status(False, error=e)

    try:
        patient_list = api.get_patients()
        doctor_list = api.get_doctors()
        appointment_list = api.get_appointments()
        treatment_list = api.get_treatments()
        invoice_list = api.get_invoices()
        results["checks"]["portal_api_lists"] = _status(
            any(row["name"] == patient_name for row in patient_list)
            and any(row["name"] == doctor_name for row in doctor_list)
            and any(row["name"] == appointment.name for row in appointment_list)
            and any(row["name"] == results["created"]["treatment"] for row in treatment_list)
            and any(row["name"] == results["created"]["invoice"] for row in invoice_list),
            {
                "patient_found": any(row["name"] == patient_name for row in patient_list),
                "doctor_found": any(row["name"] == doctor_name for row in doctor_list),
                "appointment_found": any(row["name"] == appointment.name for row in appointment_list),
                "treatment_found": any(row["name"] == results["created"]["treatment"] for row in treatment_list),
                "invoice_found": any(row["name"] == results["created"]["invoice"] for row in invoice_list),
            },
        )
    except Exception as e:
        results["checks"]["portal_api_lists"] = _status(False, error=e)

    try:
        patient_history = api.get_patient_history(patient_name)
        appointment_report = api.get_appointment_report()
        metrics = api.get_appointment_metrics()
        results["checks"]["reports_and_metrics"] = _status(
            bool(patient_history.get("timeline"))
            and any(row["name"] == appointment.name for row in appointment_report)
            and "total_patients" in metrics
            and "completed_treatments" in metrics,
            {
                "patient_history_items": len(patient_history.get("timeline") or []),
                "appointment_in_report": any(row["name"] == appointment.name for row in appointment_report),
                "metrics_snapshot": {
                    "total_patients": metrics.get("total_patients"),
                    "upcoming_appointments": metrics.get("upcoming_appointments"),
                    "completed_treatments": metrics.get("completed_treatments"),
                },
            },
        )
    except Exception as e:
        results["checks"]["reports_and_metrics"] = _status(False, error=e)

    try:
        results["checks"]["assets_and_setup"] = _status(
            _doc_exists("Report", "Patient History Report")
            and _doc_exists("Report", "Appointment Report")
            and _doc_exists("Print Format", "Patient Report")
            and _doc_exists("Print Format", "Treatment Prescription")
            and _doc_exists("Server Script", "HMS Update Appointment Status After Completion")
            and _doc_exists("Server Script", "HMS Maintain Patient Treatment History"),
            {
                "patient_history_report": _doc_exists("Report", "Patient History Report"),
                "appointment_report": _doc_exists("Report", "Appointment Report"),
                "patient_report_print": _doc_exists("Print Format", "Patient Report"),
                "treatment_prescription_print": _doc_exists("Print Format", "Treatment Prescription"),
                "status_server_script": _doc_exists("Server Script", "HMS Update Appointment Status After Completion"),
                "history_server_script": _doc_exists("Server Script", "HMS Maintain Patient Treatment History"),
            },
        )
    except Exception as e:
        results["checks"]["assets_and_setup"] = _status(False, error=e)

    try:
        scheduled = frappe.get_all(
            "Scheduled Job Type",
            filters={
                "method": [
                    "in",
                    [
                        "assignment_tech.assignment_tech.notifications.send_appointment_reminders",
                        "assignment_tech.assignment_tech.notifications.send_weekly_patient_summary",
                    ],
                ]
            },
            fields=["name", "method"],
            order_by="method asc",
        )
        results["checks"]["scheduled_jobs_present"] = _status(
            len(scheduled) == 2,
            scheduled,
        )
    except Exception as e:
        results["checks"]["scheduled_jobs_present"] = _status(False, error=e)

    try:
        send_appointment_reminders()
        reminder_queue = frappe.get_all(
            "Email Queue",
            filters={"reference_doctype": "Appointment", "reference_name": reminder_appointment.name if reminder_appointment else ""},
            fields=["name", "status", "creation", "sender", "message_id"],
            order_by="creation desc",
            limit=5,
        )
        results["checks"]["daily_reminder_job"] = _status(
            bool(reminder_queue),
            {"appointment": reminder_appointment.name if reminder_appointment else None, "emails": reminder_queue},
        )
    except Exception as e:
        results["checks"]["daily_reminder_job"] = _status(False, error=e)

    try:
        send_weekly_patient_summary()
        weekly_queue = frappe.get_all(
            "Email Queue",
            fields=["name", "status", "creation", "sender", "message_id"],
            order_by="creation desc",
            limit=10,
        )
        results["checks"]["weekly_summary_job"] = _status(
            bool(weekly_queue),
            {"recent_email_queue_sample": weekly_queue[:3]},
        )
    except Exception as e:
        results["checks"]["weekly_summary_job"] = _status(False, error=e)

    try:
        confirmation_queue = frappe.get_all(
            "Email Queue",
            filters={"reference_doctype": "Appointment", "reference_name": appointment.name},
            fields=["name", "status", "creation", "sender", "message_id"],
            order_by="creation desc",
            limit=5,
        )
        results["checks"]["appointment_confirmation_notification"] = _status(
            bool(confirmation_queue),
            {"appointment": appointment.name, "emails": confirmation_queue},
        )
    except Exception as e:
        results["checks"]["appointment_confirmation_notification"] = _status(False, error=e)

    return results
