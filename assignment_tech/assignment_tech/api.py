import frappe
from frappe import _
from frappe.utils import add_days, today, getdate, formatdate, flt

@frappe.whitelist(allow_guest=True)
def get_patients():
    """Fetch list of patients for the portal dropdown."""
    try:
        return frappe.get_list(
            "Patient",
            fields=["name", "first_name", "last_name", "contact_details", "blood_group"],
            ignore_permissions=True,
            order_by="first_name asc",
        )
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_upcoming_appointments_card():
    """Returns count of upcoming appointments for Desk Number Card."""
    from frappe.utils import nowdate
    count = frappe.db.count("Appointment", filters={
        "appointment_date": [">=", nowdate()], 
        "status": ["not in", ["Completed", "Cancelled"]]
    })
    return count

@frappe.whitelist(allow_guest=True)
def get_total_patients_card():
    """Returns total patient count for Desk Number Card."""
    return frappe.db.count("Patient")

@frappe.whitelist(allow_guest=True)
def get_completed_treatments_card():
    """Returns count of completed treatments for Desk Number Card."""
    return frappe.db.count("Treatment", filters={"status": "Completed"})

@frappe.whitelist(allow_guest=True)
def get_total_revenue_card():
    """Returns total revenue for Desk Number Card."""
    result = frappe.db.sql("SELECT SUM(total_amount) FROM `tabMedical Invoice` WHERE status = 'Paid'")
    return flt(result[0][0]) if result else 0

@frappe.whitelist(allow_guest=True)
def get_appointment_metrics():
    """Fetch data for Appointment Analytics report."""
    try:
        # 1. Status Breakdown
        stats = frappe.db.sql("""
            SELECT status, count(*) as count 
            FROM `tabAppointment` 
            GROUP BY status
        """, as_dict=True)
        
        # 2. Volume Trend (Last 7 Days)
        date_7_days_ago = add_days(today(), -7)
        trend = frappe.db.sql("""
            SELECT appointment_date, count(*) as count 
            FROM `tabAppointment` 
            WHERE appointment_date >= %s
            GROUP BY appointment_date
            ORDER BY appointment_date ASC
        """, [date_7_days_ago], as_dict=True)

        # 3. Financial Breakdown
        revenue = frappe.db.sql("""
            SELECT status, SUM(total_amount) as amount
            FROM `tabMedical Invoice`
            GROUP BY status
        """, as_dict=True)
        
        # 4. Gender Breakdown
        gender_data = frappe.db.sql("""
            SELECT gender, count(*) as count
            FROM `tabPatient`
            WHERE gender IS NOT NULL AND gender != ''
            GROUP BY gender
        """, as_dict=True)
        
        # 5. Patient Registration Growth (Last 30 Days)
        patient_growth = frappe.db.sql("""
            SELECT DATE(creation) as date, count(*) as count 
            FROM `tabPatient` 
            WHERE creation >= %s
            GROUP BY DATE(creation)
            ORDER BY date ASC
        """, [add_days(today(), -30)], as_dict=True)

        # 6. Treatment Completion Trend
        treatment_trend = frappe.db.sql("""
            SELECT treatment_date, count(*) as count
            FROM `tabTreatment`
            WHERE status = 'Completed' AND treatment_date >= %s
            GROUP BY treatment_date
            ORDER BY treatment_date ASC
        """, [add_days(today(), -30)], as_dict=True)

        return {
            "labels": [s.status for s in stats] or [],
            "counts": [s.count for s in stats] or [],
            "trend": trend or [],
            "revenue": {r.status: flt(r.amount) for r in revenue},
            "gender": {g.gender: g.count for g in gender_data},
            "total_patients": frappe.db.count("Patient"),
            "upcoming_appointments": frappe.db.count("Appointment", filters={
                "appointment_date": [">=", today()], 
                "status": ["not in", ["Completed", "Cancelled"]]
            }),
            "completed_treatments": frappe.db.count("Treatment", filters={"status": "Completed"}),
            "patient_growth": patient_growth or [],
            "treatment_trend": treatment_trend or []
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Analytics Report Error")
        return {"labels": [], "counts": [], "trend": [], "revenue": {}, "gender": {}, "error": str(e)}

@frappe.whitelist(allow_guest=True)
def get_patient_history(patient_id):
    """Fetch consolidated medical history for a specific patient."""
    if not patient_id:
        return {}
        
    try:
        # 1. Fetch Patient Meta
        patient = frappe.get_doc("Patient", patient_id)
        
        age = ""
        if patient.dob:
            from datetime import date
            dob = getdate(patient.dob)
            today_date = date.today()
            age = today_date.year - dob.year - ((today_date.month, today_date.day) < (dob.month, dob.day))

        meta = {
            "name": f"{patient.first_name} {patient.last_name or ''}",
            "gender": patient.gender,
            "age": age,
            "blood_group": patient.blood_group,
            "allergies": patient.allergies or "None reported",
            "medical_history": patient.medical_history
        }

        # 2. Fetch Treatments
        treatments = frappe.get_list("Treatment", 
            filters={"patient": patient_id},
            fields=["name", "doctor", "diagnosis", "treatment_date", "status", "prescription", "notes", "follow_up_date"],
            order_by="treatment_date desc",
            ignore_permissions=True
        )
        
        # 3. Fetch Lab Tests
        lab_tests = frappe.get_list("Lab Test",
            filters={"patient": patient_id},
            fields=["name", "doctor", "test_name", "test_date", "status", "results"],
            order_by="test_date desc",
            ignore_permissions=True
        )

        # 4. Fetch Invoices
        invoices = frappe.get_list("Medical Invoice",
            filters={"patient": patient_id},
            fields=["name", "total_amount", "status", "creation", "treatment"],
            order_by="creation desc",
            ignore_permissions=True
        )
        
        # Consolidate
        history = []
        
        for t in treatments:
            details = f"Prescription: {t.prescription or '-'}\nNotes: {t.notes or '-'}"
            if t.follow_up_date:
                details += f"\n\n**Next Follow-up: {formatdate(t.follow_up_date)}**"

            history.append({
                "type": "Treatment",
                "raw_date": str(t.treatment_date),
                "date": formatdate(t.treatment_date),
                "title": t.diagnosis,
                "meta": f"Doctor: {t.doctor} • Status: {t.status}",
                "details": details,
                "icon": "pill"
            })
            
        for l in lab_tests:
            history.append({
                "type": "Lab Test",
                "raw_date": str(l.test_date),
                "date": formatdate(l.test_date),
                "title": l.test_name,
                "meta": f"Doctor: {l.doctor} • Status: {l.status}",
                "details": f"Results: {l.results or 'Pending'}",
                "icon": "microscope"
            })

        for inv in invoices:
            history.append({
                "type": "Invoice",
                "raw_date": str(inv.creation.date()),
                "date": formatdate(inv.creation.date()),
                "title": f"Invoice: {inv.name}",
                "meta": f"Amount: {frappe.format(inv.total_amount, 'Currency', 'INR')} • Status: {inv.status}",
                "details": f"Linked Treatment: {inv.treatment or 'N/A'}",
                "icon": "banknote"
            })
            
        history.sort(key=lambda x: x['raw_date'], reverse=True)
        
        return {
            "meta": meta,
            "timeline": history
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Patient History Report Error")
        return {"meta": {}, "timeline": [], "error": str(e)}

@frappe.whitelist(allow_guest=True)
def get_doctors():
    """Fetch list of doctors for the portal."""
    try:
        return frappe.get_list(
            "Doctor",
            fields=[
                "name",
                "first_name",
                "last_name",
                "specialization",
                "contact_details",
                "email",
                "available_days",
                "consultation_fee",
            ],
            ignore_permissions=True,
            order_by="first_name asc",
        )
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_appointments():
    """Fetch all appointments for the portal."""
    try:
        return frappe.get_list("Appointment", fields=["name", "patient", "doctor", "appointment_date", "appointment_time", "status"], ignore_permissions=True, order_by="appointment_date desc")
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_appointment_report():
    """Fetch scheduled and completed visits for the appointment report."""
    try:
        return frappe.get_list(
            "Appointment",
            fields=["name", "patient", "doctor", "appointment_date", "appointment_time", "status"],
            filters={"status": ["in", ["Scheduled", "Completed"]]},
            ignore_permissions=True,
            order_by="appointment_date desc, appointment_time desc",
        )
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_treatments():
    """Fetch all treatments for the portal."""
    try:
        return frappe.get_list("Treatment", fields=["name", "patient", "doctor", "treatment_date", "diagnosis", "status"], ignore_permissions=True, order_by="treatment_date desc")
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_invoices():
    """Fetch all medical invoices for the portal."""
    try:
        return frappe.get_list(
            "Medical Invoice",
            fields=["name", "patient", "treatment", "total_amount", "status"],
            ignore_permissions=True,
            order_by="modified desc",
        )
    except Exception:
        return []

@frappe.whitelist(allow_guest=True)
def get_print_formats(doc_type):
    """Fetch active print formats for a specific DocType."""
    if not doc_type:
        return []

    try:
        default_print_format = frappe.get_meta(doc_type).default_print_format
        print_formats = frappe.get_list(
            "Print Format",
            filters={
                "doc_type": doc_type,
                "disabled": 0,
            },
            fields=["name", "doc_type"],
            ignore_permissions=True,
            order_by="name asc",
        )

        for print_format in print_formats:
            print_format["is_default"] = print_format.name == default_print_format

        return print_formats
    except Exception:
        return []

@frappe.whitelist()
def backfill_patient_treatment_history(patient=None):
    """Rebuild treatment history summaries for one patient or all patients."""
    try:
        patient_filters = {"name": patient} if patient else {}
        patients = frappe.get_all("Patient", filters=patient_filters, fields=["name"], ignore_permissions=True)

        updated = 0
        for row in patients:
            treatments = frappe.get_all(
                "Treatment",
                filters={"patient": row.name},
                fields=["treatment_date", "diagnosis", "status", "doctor"],
                order_by="treatment_date desc, modified desc",
                ignore_permissions=True,
            )

            summary = "\n".join(
                f"{t.treatment_date}: {t.diagnosis} ({t.status}) - {t.doctor}"
                for t in treatments
                if t.treatment_date and t.diagnosis
            )

            frappe.db.set_value(
                "Patient",
                row.name,
                "treatment_history_summary",
                summary or None,
                update_modified=False,
            )
            updated += 1

        frappe.db.commit()
        return {"updated": updated, "patient": patient or "ALL"}
    except Exception:
        frappe.log_error(frappe.get_traceback(), "Backfill Patient Treatment History Error")
        raise

@frappe.whitelist()
def sync_dashboard():

    """Stricly syncs the dashboard by deleting old records and recreating them."""
    try:
        # 1. Clear old records to prevent caching
        frappe.db.delete("Dashboard", {"name": "Hospital Operations Dashboard"})
        frappe.db.delete("Dashboard Chart", {"module": "assignment_tech"})
        frappe.db.delete("Number Card", {"module": "assignment_tech"})
        
        # 2. Recreate using refined logic
        from assignment_tech.assignment_tech.patches.post_model_sync.create_hms_dashboard import execute
        execute()
        
        frappe.db.commit()
        return "Dashboard Hard-Reset Successful"
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Strict Sync Error")
        return f"Error: {str(e)}"
