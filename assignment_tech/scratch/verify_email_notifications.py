import frappe


def get_email_setup():
    scheduled_job_columns = set(frappe.db.get_table_columns("Scheduled Job Type") or [])
    scheduled_job_fields = ["name", "method"]
    if "stopped" in scheduled_job_columns:
        scheduled_job_fields.append("stopped")
    if "enabled" in scheduled_job_columns:
        scheduled_job_fields.append("enabled")

    email_accounts = frappe.get_all(
        "Email Account",
        fields=[
            "name",
            "email_id",
            "default_outgoing",
            "enable_outgoing",
            "service",
            "smtp_server",
            "smtp_port",
        ],
        order_by="name asc",
    )

    scheduled_jobs = frappe.get_all(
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
        fields=scheduled_job_fields,
        order_by="method asc",
    )

    recent_queue = frappe.get_all(
        "Email Queue",
        fields=["name", "status", "creation", "sender", "message_id", "reference_doctype", "reference_name"],
        order_by="creation desc",
        limit=10,
    )

    return {
        "email_accounts": email_accounts,
        "scheduled_jobs": scheduled_jobs,
        "recent_queue": recent_queue,
    }


def get_recent_errors(limit=10):
    try:
        errors = frappe.get_all(
            "Error Log",
            fields=["name", "creation", "method"],
            order_by="creation desc",
            limit=int(limit),
        )
    except Exception:
        errors = []

    return {"errors": errors}


def inspect_queue_processing():
    email_job_filters = {
        "method": [
            "like",
            "%email%",
        ]
    }

    scheduled_job_columns = set(frappe.db.get_table_columns("Scheduled Job Type") or [])
    scheduled_job_fields = ["name", "method"]
    if "stopped" in scheduled_job_columns:
        scheduled_job_fields.append("stopped")
    if "frequency" in scheduled_job_columns:
        scheduled_job_fields.append("frequency")

    email_jobs = frappe.get_all(
        "Scheduled Job Type",
        filters=email_job_filters,
        fields=scheduled_job_fields,
        order_by="method asc",
        limit=50,
    )

    queue_rows = frappe.get_all(
        "Email Queue",
        fields=["name", "status", "creation", "modified", "sender", "message_id", "reference_doctype", "reference_name"],
        order_by="creation desc",
        limit=20,
    )

    singles = {}
    for doctype, field in [
        ("System Settings", "enable_scheduler"),
        ("System Settings", "time_zone"),
        ("Email Domain", "name"),
    ]:
        try:
            if doctype == "Email Domain":
                singles["email_domains"] = frappe.get_all("Email Domain", fields=["name"], limit=20)
            else:
                singles[f"{doctype}.{field}"] = frappe.db.get_single_value(doctype, field)
        except Exception as e:
            singles[f"{doctype}.{field}"] = str(e)

    return {
        "email_jobs": email_jobs,
        "queue_rows": queue_rows,
        "settings": singles,
    }


def send_test_email(recipient, sender=None):
    if not recipient:
        frappe.throw("recipient is required")

    default_sender = sender or frappe.db.get_value(
        "Email Account", {"default_outgoing": 1, "enable_outgoing": 1}, "email_id"
    )

    frappe.sendmail(
        recipients=[recipient],
        sender=default_sender,
        subject="HMS Notification Verification Test",
        message=(
            "<p>This is a real-time HMS notification verification email.</p>"
            f"<p>Recipient: {recipient}</p>"
            f"<p>Sender requested: {default_sender or 'System Default'}</p>"
        ),
        delayed=False,
    )

    frappe.db.commit()

    latest = frappe.get_all(
        "Email Queue",
        fields=["name", "status", "creation", "sender", "message_id"],
        order_by="creation desc",
        limit=1,
    )

    return {
        "recipient": recipient,
        "sender": default_sender,
        "latest_queue": latest[0] if latest else None,
    }


def send_reminder_preview(recipient, sender=None):
    if not recipient:
        frappe.throw("recipient is required")

    default_sender = sender or frappe.db.get_value(
        "Email Account", {"default_outgoing": 1, "enable_outgoing": 1}, "email_id"
    )

    frappe.sendmail(
        recipients=[recipient],
        sender=default_sender,
        subject="Friendly Reminder: Upcoming Appointment Preview",
        message=(
            "<p>This is a real-time preview of the HMS appointment reminder notification.</p>"
            "<p>Example reminder content for an upcoming visit.</p>"
        ),
        delayed=False,
    )

    frappe.db.commit()
    latest = frappe.get_all(
        "Email Queue",
        fields=["name", "status", "creation", "sender", "message_id"],
        order_by="creation desc",
        limit=1,
    )
    return {"recipient": recipient, "sender": default_sender, "latest_queue": latest[0] if latest else None}


def send_weekly_summary_preview(recipient, sender=None):
    if not recipient:
        frappe.throw("recipient is required")

    default_sender = sender or frappe.db.get_value(
        "Email Account", {"default_outgoing": 1, "enable_outgoing": 1}, "email_id"
    )

    frappe.sendmail(
        recipients=[recipient],
        sender=default_sender,
        subject="HMS Weekly Review Preview",
        message=(
            "<p>This is a real-time preview of the HMS weekly patient summary report.</p>"
            "<p>It represents the scheduled weekly report mail flow.</p>"
        ),
        delayed=False,
    )

    frappe.db.commit()
    latest = frappe.get_all(
        "Email Queue",
        fields=["name", "status", "creation", "sender", "message_id"],
        order_by="creation desc",
        limit=1,
    )
    return {"recipient": recipient, "sender": default_sender, "latest_queue": latest[0] if latest else None}
