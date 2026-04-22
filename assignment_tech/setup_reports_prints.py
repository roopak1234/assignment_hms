from __future__ import unicode_literals
import frappe

def set_default_print_format(doc_type, print_format_name):
    if not (doc_type and print_format_name):
        return

    if not frappe.db.exists("Print Format", print_format_name):
        return

    property_setter = frappe.db.exists(
        "Property Setter",
        {
            "doctype_or_field": "DocType",
            "doc_type": doc_type,
            "property": "default_print_format",
        },
    )

    if property_setter:
        frappe.db.set_value("Property Setter", property_setter, "value", print_format_name)
    else:
        frappe.make_property_setter(
            {
                "doctype_or_field": "DocType",
                "doctype": doc_type,
                "property": "default_print_format",
                "property_type": "Data",
                "value": print_format_name,
            }
        )

def create_reports_and_prints():
    # --- 1. PATIENT HISTORY REPORT ---
    if not frappe.db.exists("Report", "Patient History Report"):
        frappe.get_doc({
            "doctype": "Report",
            "name": "Patient History Report",
            "report_name": "Patient History Report",
            "ref_doctype": "Patient",
            "report_type": "Query Report",
            "is_standard": "Yes",
            "module": "assignment_tech",
            "query": """
            SELECT 
                t.patient AS "Patient",
                p.first_name AS "First Name",
                t.doctor AS "Doctor",
                t.treatment_date AS "Date:Date",
                t.diagnosis AS "Diagnosis",
                t.status AS "Status"
            FROM `tabTreatment` t
            LEFT JOIN `tabPatient` p ON p.name = t.patient
            ORDER BY t.treatment_date DESC
            """
        }).insert(ignore_permissions=True)
        print("Created Patient History Report")

    # --- 2. APPOINTMENT STATUS REPORT ---
    if not frappe.db.exists("Report", "Appointment Status Report"):
        frappe.get_doc({
            "doctype": "Report",
            "name": "Appointment Status Report",
            "report_name": "Appointment Status Report",
            "ref_doctype": "Appointment",
            "report_type": "Query Report",
            "is_standard": "Yes",
            "module": "assignment_tech",
            "query": """
            SELECT 
                name AS "Appointment ID",
                patient AS "Patient",
                doctor AS "Doctor",
                appointment_date AS "Date:Date",
                appointment_time AS "Time:Time",
                status AS "Status"
            FROM `tabAppointment`
            ORDER BY appointment_date DESC
            """
        }).insert(ignore_permissions=True)
        print("Created Appointment Status Report")

    # --- 3. APPOINTMENT REPORT ---
    if not frappe.db.exists("Report", "Appointment Report"):
        frappe.get_doc({
            "doctype": "Report",
            "name": "Appointment Report",
            "report_name": "Appointment Report",
            "ref_doctype": "Appointment",
            "report_type": "Query Report",
            "is_standard": "Yes",
            "module": "assignment_tech",
            "query": """
            SELECT
                name AS "Appointment ID",
                patient AS "Patient",
                doctor AS "Doctor",
                appointment_date AS "Date:Date",
                appointment_time AS "Time:Time",
                status AS "Status"
            FROM `tabAppointment`
            WHERE status IN ('Scheduled', 'Completed')
            ORDER BY appointment_date DESC, appointment_time DESC
            """
        }).insert(ignore_permissions=True)
        print("Created Appointment Report")

    # --- 4. PATIENT ID PRINT FORMAT ---
    if not frappe.db.exists("Print Format", "Patient ID Form"):
        frappe.get_doc({
            "doctype": "Print Format",
            "name": "Patient ID Form",
            "doc_type": "Patient",
            "module": "assignment_tech",
            "standard": "Yes",
            "custom_format": 1,
            "format_data": "[]",
            "html": """
            <style>
                :root { --ink: #0f172a; --muted: #475569; --primary: #2563eb; --accent: #0891b2; --soft: #e0f2fe; --line: #d8e6f5; }
                .patient-card { font-family: "Helvetica Neue", Arial, sans-serif; color: var(--ink); }
                .card-shell { border: 1px solid var(--line); border-radius: 28px; overflow: hidden; background: #fff; max-width: 760px; }
                .card-top { background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 55%, #0891b2 100%); padding: 26px 28px 24px; color: #fff; position: relative; }
                .card-top:after { content: ""; position: absolute; right: -38px; bottom: -56px; width: 160px; height: 160px; border-radius: 50%; background: rgba(255,255,255,0.08); }
                .eyebrow { font-size: 11px; letter-spacing: 0.22em; text-transform: uppercase; opacity: 0.78; margin-bottom: 8px; }
                .title-row { display: flex; justify-content: space-between; gap: 16px; align-items: flex-start; }
                .title { font-size: 28px; font-weight: 800; letter-spacing: -0.03em; margin: 0 0 6px; }
                .subtitle { font-size: 13px; line-height: 1.6; max-width: 420px; opacity: 0.88; }
                .id-pill { background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.18); border-radius: 18px; padding: 12px 16px; min-width: 170px; }
                .id-label { font-size: 10px; letter-spacing: 0.16em; text-transform: uppercase; opacity: 0.78; }
                .id-value { font-size: 18px; font-weight: 800; margin-top: 5px; }
                .card-body { padding: 22px 24px 26px; }
                .chip-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 14px; }
                .chip { background: #f8fbff; border: 1px solid var(--line); border-radius: 18px; padding: 14px 16px; }
                .chip-label { font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); margin-bottom: 6px; }
                .chip-value { font-size: 16px; font-weight: 700; line-height: 1.35; }
                .grid { display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 14px; }
                .panel { border: 1px solid var(--line); border-radius: 20px; overflow: hidden; background: #fff; }
                .panel-head { padding: 14px 18px; border-bottom: 1px solid var(--line); background: linear-gradient(180deg, #fbfdff 0%, #f2f8fe 100%); }
                .panel-title { font-size: 15px; font-weight: 800; margin: 0; }
                .panel-sub { font-size: 11px; color: var(--muted); margin-top: 4px; }
                .panel-body { padding: 18px; }
                .field { padding: 12px 14px; border-radius: 16px; background: #f8fbff; margin-bottom: 10px; }
                .field:last-child { margin-bottom: 0; }
                .field-label { font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); margin-bottom: 7px; }
                .field-value { font-size: 14px; font-weight: 700; line-height: 1.5; }
                .text-block { white-space: pre-line; font-size: 14px; line-height: 1.75; color: #1e293b; }
                .flag { margin-top: 14px; padding: 10px 14px; border-radius: 999px; background: var(--soft); color: #075985; font-size: 12px; font-weight: 700; display: inline-flex; }
                .footer { margin-top: 14px; color: var(--muted); font-size: 11px; display: flex; justify-content: space-between; gap: 12px; }
            </style>
            <div class="patient-card">
                <div class="card-shell">
                    <div class="card-top">
                        <div class="eyebrow">Hospital Management System</div>
                        <div class="title-row">
                            <div>
                                <div class="title">Patient Profile Card</div>
                                <div class="subtitle">A polished quick-reference format for front desk validation, emergency context, and clinical identification.</div>
                            </div>
                            <div class="id-pill">
                                <div class="id-label">Patient ID</div>
                                <div class="id-value">{{ doc.name }}</div>
                            </div>
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="chip-row">
                            <div class="chip"><div class="chip-label">Patient Name</div><div class="chip-value">{{ doc.first_name }} {{ doc.last_name or "" }}</div></div>
                            <div class="chip"><div class="chip-label">Blood Group</div><div class="chip-value">{{ doc.blood_group or "Not Added" }}</div></div>
                            <div class="chip"><div class="chip-label">Gender</div><div class="chip-value">{{ doc.gender or "Not Added" }}</div></div>
                        </div>
                        <div class="grid">
                            <div class="panel">
                                <div class="panel-head">
                                    <div class="panel-title">Contact & Identity</div>
                                    <div class="panel-sub">Key details for communication and intake</div>
                                </div>
                                <div class="panel-body">
                                    <div class="field"><div class="field-label">Phone</div><div class="field-value">{{ doc.contact_details or "Not Added" }}</div></div>
                                    <div class="field"><div class="field-label">Email</div><div class="field-value">{{ doc.email or "Not Added" }}</div></div>
                                    <div class="field"><div class="field-label">Address</div><div class="field-value">{{ doc.address or "Not Added" }}</div></div>
                                    <div class="flag">Active HMS Patient Record</div>
                                </div>
                            </div>
                            <div class="panel">
                                <div class="panel-head">
                                    <div class="panel-title">Safety Snapshot</div>
                                    <div class="panel-sub">Emergency and care-preparation highlights</div>
                                </div>
                                <div class="panel-body">
                                    <div class="field"><div class="field-label">Emergency Contact</div><div class="field-value">{{ doc.emergency_contact or "Not Added" }}</div></div>
                                    <div class="field"><div class="field-label">Medical History</div><div class="text-block">{{ doc.medical_history or "No medical history recorded." }}</div></div>
                                    <div class="field"><div class="field-label">Allergies</div><div class="text-block">{{ doc.allergies or "No allergies recorded." }}</div></div>
                                </div>
                            </div>
                        </div>
                        <div class="footer">
                            <div>Generated from HMS patient registry.</div>
                            <div>{{ frappe.utils.formatdate(frappe.utils.nowdate()) }}</div>
                        </div>
                    </div>
                </div>
            </div>
            """
        }).insert(ignore_permissions=True)
        print("Created Patient ID Print Format")

    # --- 5. PATIENT REPORT PRINT FORMAT ---
    if not frappe.db.exists("Print Format", "Patient Report"):
        frappe.get_doc({
            "doctype": "Print Format",
            "name": "Patient Report",
            "doc_type": "Patient",
            "module": "assignment_tech",
            "standard": "Yes",
            "custom_format": 1,
            "format_data": "[]",
            "html": """
            <style>
                .patient-report { font-family: Helvetica, sans-serif; color: #111827; }
                .report-header { border-bottom: 2px solid #0f172a; padding-bottom: 12px; margin-bottom: 18px; }
                .report-title { font-size: 24px; font-weight: 700; margin: 0 0 4px; }
                .meta-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 20px; margin: 18px 0; }
                .meta-card, .history-card { border: 1px solid #d1d5db; border-radius: 10px; padding: 14px; background: #fff; }
                .section-title { font-size: 15px; font-weight: 700; margin: 0 0 10px; color: #1f2937; }
                .value { white-space: pre-line; line-height: 1.5; color: #374151; }
            </style>
            <div class="patient-report">
                <div class="report-header">
                    <div class="report-title">Patient Report</div>
                    <div>Patient ID: {{ doc.name }}</div>
                </div>
                <div class="meta-grid">
                    <div class="meta-card">
                        <div class="section-title">Personal Details</div>
                        <div class="value"><strong>Name:</strong> {{ doc.first_name }} {{ doc.last_name or "" }}<br><strong>Date of Birth:</strong> {{ doc.get_formatted("dob") or "-" }}<br><strong>Gender:</strong> {{ doc.gender or "-" }}<br><strong>Blood Group:</strong> {{ doc.blood_group or "-" }}</div>
                    </div>
                    <div class="meta-card">
                        <div class="section-title">Contact Details</div>
                        <div class="value"><strong>Phone:</strong> {{ doc.contact_details or "-" }}<br><strong>Email:</strong> {{ doc.email or "-" }}<br><strong>Emergency:</strong> {{ doc.emergency_contact or "-" }}<br><strong>Address:</strong> {{ doc.address or "-" }}</div>
                    </div>
                </div>
                <div class="history-card" style="margin-bottom: 16px;">
                    <div class="section-title">Medical History</div>
                    <div class="value">{{ doc.medical_history or "No medical history recorded." }}</div>
                </div>
                <div class="history-card" style="margin-bottom: 16px;">
                    <div class="section-title">Treatment History Summary</div>
                    <div class="value">{{ doc.treatment_history_summary or "No treatments recorded." }}</div>
                </div>
                <div class="history-card">
                    <div class="section-title">Allergies</div>
                    <div class="value">{{ doc.allergies or "No allergies recorded." }}</div>
                </div>
            </div>
            """
        }).insert(ignore_permissions=True)
        print("Created Patient Report Print Format")

    # --- 6. TREATMENT PRESCRIPTION PRINT FORMAT ---
    if not frappe.db.exists("Print Format", "Treatment Prescription"):
        frappe.get_doc({
            "doctype": "Print Format",
            "name": "Treatment Prescription",
            "doc_type": "Treatment",
            "module": "assignment_tech",
            "standard": "Yes",
            "custom_format": 1,
            "format_data": "[]",
            "html": """
            <style>
                :root { --ink: #0f172a; --muted: #475569; --line: #d9e3f0; --panel: #f8fbff; --primary: #2563eb; --accent: #0f766e; --soft: #e0f2fe; }
                .rx-sheet { font-family: "Helvetica Neue", Arial, sans-serif; color: var(--ink); }
                .rx-frame { border: 1px solid var(--line); border-radius: 28px; overflow: hidden; background: #fff; }
                .rx-top { padding: 26px 28px 24px; background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 38%, #ecfeff 100%); border-bottom: 1px solid var(--line); }
                .rx-topbar { display: flex; justify-content: space-between; gap: 18px; align-items: flex-start; }
                .rx-brand { max-width: 65%; }
                .rx-eyebrow { font-size: 11px; letter-spacing: 0.2em; text-transform: uppercase; color: #1d4ed8; margin-bottom: 8px; }
                .rx-title { font-size: 30px; font-weight: 800; letter-spacing: -0.03em; margin: 0 0 6px; }
                .rx-subtitle { font-size: 13px; line-height: 1.6; color: var(--muted); }
                .rx-badge { padding: 12px 16px; border-radius: 18px; background: #fff; border: 1px solid rgba(37, 99, 235, 0.18); min-width: 180px; box-shadow: 0 10px 26px rgba(37, 99, 235, 0.08); }
                .rx-badge-label { font-size: 10px; letter-spacing: 0.16em; text-transform: uppercase; color: var(--muted); margin-bottom: 5px; }
                .rx-badge-value { font-size: 18px; font-weight: 800; }
                .rx-body { padding: 22px 26px 28px; }
                .rx-grid { display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 16px; }
                .rx-card { border: 1px solid var(--line); border-radius: 20px; background: #fff; overflow: hidden; }
                .rx-card-head { padding: 14px 18px; border-bottom: 1px solid var(--line); background: linear-gradient(180deg, #fbfdff 0%, #f4f9ff 100%); }
                .rx-card-title { font-size: 15px; font-weight: 800; margin: 0; }
                .rx-card-sub { font-size: 11px; color: var(--muted); margin-top: 4px; }
                .rx-card-body { padding: 18px; }
                .rx-meta { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }
                .rx-field { padding: 12px 14px; border-radius: 16px; background: var(--panel); }
                .rx-label { font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); margin-bottom: 7px; }
                .rx-value { font-size: 14px; font-weight: 700; line-height: 1.45; }
                .rx-diagnosis { padding: 16px 18px; border-radius: 18px; background: linear-gradient(180deg, #eff6ff 0%, #f8fbff 100%); border: 1px solid #cfe1fb; font-size: 15px; line-height: 1.7; }
                .status-pill { display: inline-flex; padding: 8px 12px; border-radius: 999px; background: var(--soft); color: #0369a1; font-size: 12px; font-weight: 700; margin-top: 14px; }
                .rx-mark { display: inline-flex; align-items: center; justify-content: center; width: 62px; height: 62px; border-radius: 18px; background: linear-gradient(135deg, #1d4ed8 0%, #0f766e 100%); color: #fff; font-size: 27px; font-weight: 800; box-shadow: 0 12px 32px rgba(37, 99, 235, 0.18); }
                .rx-script { margin-top: 16px; padding: 18px 20px; border-radius: 18px; border: 1px dashed #9db7e5; background: #fcfdff; min-height: 210px; }
                .rx-script pre { margin: 0; white-space: pre-wrap; word-break: break-word; font-family: Georgia, "Times New Roman", serif; font-size: 17px; line-height: 1.85; color: #0f172a; }
                .rx-notes { white-space: pre-line; font-size: 14px; line-height: 1.75; color: #334155; }
                .rx-followup { margin-top: 14px; padding: 12px 14px; border-radius: 14px; background: #ecfeff; border: 1px solid #bae6fd; color: #155e75; font-size: 13px; font-weight: 700; }
                .rx-footer { display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; margin-top: 20px; }
                .rx-sign { width: 220px; text-align: center; }
                .rx-sign-line { height: 1px; background: #0f172a; margin-bottom: 8px; }
                .rx-sign-label { font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); }
                .rx-footnote { font-size: 11px; color: var(--muted); max-width: 340px; line-height: 1.6; }
            </style>
            <div class="rx-sheet">
                <div class="rx-frame">
                    <div class="rx-top">
                        <div class="rx-topbar">
                            <div class="rx-brand">
                                <div class="rx-eyebrow">Hospital Management System</div>
                                <div class="rx-title">Treatment Prescription</div>
                                <div class="rx-subtitle">A refined prescription sheet that combines treatment context, medication guidance, and follow-up direction in one printable clinical format.</div>
                            </div>
                            <div class="rx-badge">
                                <div class="rx-badge-label">Treatment ID</div>
                                <div class="rx-badge-value">{{ doc.name }}</div>
                            </div>
                        </div>
                    </div>
                    <div class="rx-body">
                        <div class="rx-grid">
                            <div class="rx-card">
                                <div class="rx-card-head">
                                    <div class="rx-card-title">Consultation Snapshot</div>
                                    <div class="rx-card-sub">Doctor, patient, diagnosis, and case status</div>
                                </div>
                                <div class="rx-card-body">
                                    <div class="rx-meta">
                                        <div class="rx-field"><div class="rx-label">Doctor</div><div class="rx-value">{{ doc.doctor }}</div></div>
                                        <div class="rx-field"><div class="rx-label">Patient</div><div class="rx-value">{{ doc.patient }}</div></div>
                                        <div class="rx-field"><div class="rx-label">Treatment Date</div><div class="rx-value">{{ doc.get_formatted("treatment_date") }}</div></div>
                                        <div class="rx-field"><div class="rx-label">Appointment</div><div class="rx-value">{{ doc.appointment or "Not Linked" }}</div></div>
                                    </div>
                                    <div class="status-pill">{{ doc.status or "Pending" }}</div>
                                    <div style="margin-top: 16px;">
                                        <div class="rx-label" style="margin-bottom: 10px;">Diagnosis</div>
                                        <div class="rx-diagnosis">{{ doc.diagnosis }}</div>
                                    </div>
                                    <div style="margin-top: 16px;">
                                        <div class="rx-label" style="margin-bottom: 10px;">Clinical Notes</div>
                                        <div class="rx-notes">{{ doc.notes or "No treatment notes recorded." }}</div>
                                        {% if doc.follow_up_date %}
                                            <div class="rx-followup">Next Follow-up: {{ doc.get_formatted("follow_up_date") }}</div>
                                        {% endif %}
                                    </div>
                                </div>
                            </div>
                            <div class="rx-card">
                                <div class="rx-card-head">
                                    <div class="rx-card-title">Prescription Order</div>
                                    <div class="rx-card-sub">Medication, dosage, and patient instructions</div>
                                </div>
                                <div class="rx-card-body">
                                    <div style="display: flex; align-items: center; gap: 14px; margin-bottom: 16px;">
                                        <div class="rx-mark">Rx</div>
                                        <div>
                                            <div class="rx-card-title" style="margin: 0;">Medication Sheet</div>
                                            <div class="rx-card-sub">Prepared for dispensing and care continuity</div>
                                        </div>
                                    </div>
                                    <div class="rx-script">
                                        <pre>{{ doc.prescription or "No prescription added." }}</pre>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="rx-footer">
                            <div class="rx-footnote">This prescription was generated from the HMS treatment record and should be retained by the patient and care team for follow-up reference.</div>
                            <div class="rx-sign">
                                <div class="rx-sign-line"></div>
                                <div class="rx-sign-label">Doctor Signature</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            """
        }).insert(ignore_permissions=True)
        print("Created Treatment Prescription Print Format")

    set_default_print_format("Patient", "Patient ID Form")
    set_default_print_format("Treatment", "Treatment Prescription")

    frappe.db.commit()
    print("Reports and Print Formats Initialization Complete.")
