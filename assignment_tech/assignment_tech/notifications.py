import frappe
from frappe.utils import formatdate, get_time, add_days, today, now_datetime, add_to_date

def send_appointment_confirmation(doc, method=None):
    """Sends a premium email confirmation when an appointment is created."""
    try:
        patient = frappe.get_doc("Patient", doc.patient)
        doctor = frappe.get_doc("Doctor", doc.doctor)
        
        if not patient.email:
            frappe.log_error(f"Patient {patient.name} has no email address. Skipping confirmation.", "Appointment Notification Error")
            return

        subject = f"Appointment Confirmed: {doc.name}"
        
        # Premium HTML Template
        message = f"""
        <div style="background-color: #f8fafc; padding: 40px 20px; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #1e293b;">
            <div style="max-width: 600px; margin: 0 auto; background: #ffffff; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);">
                <div style="background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%); padding: 30px; text-align: center;">
                    <h2 style="color: #ffffff; margin: 0; font-size: 24px; font-weight: 700;">Appointment Confirmed</h2>
                    <p style="color: #bfdbfe; margin-top: 8px; font-size: 16px;">We look forward to seeing you!</p>
                </div>
                
                <div style="padding: 30px;">
                    <p style="font-size: 16px; line-height: 1.6;">Dear <strong>{patient.first_name}</strong>,</p>
                    <p style="font-size: 16px; line-height: 1.6; color: #64748b;">Your appointment has been successfully scheduled. Here are the details:</p>
                    
                    <div style="background: #f1f5f9; border-radius: 12px; padding: 20px; margin: 24px 0;">
                        <table style="width: 100%; border-collapse: collapse;">
                            <tr>
                                <td style="padding: 8px 0; color: #94a3b8; font-size: 14px; width: 100px;">Doctor</td>
                                <td style="padding: 8px 0; color: #1e293b; font-weight: 600;">Dr. {doctor.first_name} {doctor.last_name or ''}</td>
                            </tr>
                            <tr>
                                <td style="padding: 8px 0; color: #94a3b8; font-size: 14px;">Date</td>
                                <td style="padding: 8px 0; color: #1e293b; font-weight: 600;">{formatdate(doc.appointment_date)}</td>
                            </tr>
                            <tr>
                                <td style="padding: 8px 0; color: #94a3b8; font-size: 14px;">Time</td>
                                <td style="padding: 8px 0; color: #1e293b; font-weight: 600;">{doc.appointment_time}</td>
                            </tr>
                        </table>
                    </div>
                    
                    <p style="font-size: 14px; color: #64748b; line-height: 1.6; text-align: center; font-style: italic;">
                        Please arrive 15 minutes before your scheduled time for check-in.
                    </p>
                </div>
                
                <div style="background: #f8fafc; padding: 20px; text-align: center; border-top: 1px solid #e2e8f0;">
                    <p style="font-size: 12px; color: #94a3b8; margin: 0;">&copy; {today().split('-')[0]} HMS Portal. All rights reserved.</p>
                </div>
            </div>
        </div>
        """
        
        frappe.sendmail(
            recipients=[patient.email],
            subject=subject,
            message=message,
            reference_doctype=doc.doctype,
            reference_name=doc.name
        )
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Appointment Confirmation Error")

def send_appointment_reminders():
    """Daily task to send premium reminders for appointments happening tomorrow."""
    try:
        tomorrow = add_days(today(), 1)
        
        appointments = frappe.get_all("Appointment", 
            filters={
                "appointment_date": tomorrow,
                "status": ["not in", ["Cancelled", "Completed"]]
            },
            fields=["name", "patient", "doctor", "appointment_date", "appointment_time"]
        )
        
        for apt in appointments:
            patient = frappe.get_doc("Patient", apt.patient)
            doctor = frappe.get_doc("Doctor", apt.doctor)
            
            if not patient.email:
                continue

            subject = f"Friendly Reminder: Your Appointment Tomorrow ({apt.name})"
            
            # Premium HTML Template
            message = f"""
            <div style="background-color: #fffbeb; padding: 40px 20px; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #451a03;">
                <div style="max-width: 600px; margin: 0 auto; background: #ffffff; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);">
                    <div style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); padding: 30px; text-align: center;">
                        <h2 style="color: #ffffff; margin: 0; font-size: 24px; font-weight: 700;">Upcoming Appointment</h2>
                        <p style="color: #fef3c7; margin-top: 8px; font-size: 16px;">Just a friendly reminder for tomorrow</p>
                    </div>
                    
                    <div style="padding: 30px;">
                        <p style="font-size: 16px; line-height: 1.6;">Hi <strong>{patient.first_name}</strong>,</p>
                        <p style="font-size: 16px; line-height: 1.6; color: #78350f;">This is a reminder for your visit scheduled for tomorrow.</p>
                        
                        <div style="background: #fffbef; border: 1px solid #fde68a; border-radius: 12px; padding: 20px; margin: 24px 0;">
                            <table style="width: 100%; border-collapse: collapse;">
                                <tr>
                                    <td style="padding: 8px 0; color: #b45309; font-size: 14px; width: 100px;">Doctor</td>
                                    <td style="padding: 8px 0; color: #451a03; font-weight: 600;">Dr. {doctor.first_name} {doctor.last_name or ''}</td>
                                </tr>
                                <tr>
                                    <td style="padding: 8px 0; color: #b45309; font-size: 14px;">Date</td>
                                    <td style="padding: 8px 0; color: #451a03; font-weight: 600;">{formatdate(apt.appointment_date)}</td>
                                </tr>
                                <tr>
                                    <td style="padding: 8px 0; color: #b45309; font-size: 14px;">Time</td>
                                    <td style="padding: 8px 0; color: #451a03; font-weight: 600;">{apt.appointment_time}</td>
                                </tr>
                            </table>
                        </div>
                        
                        <p style="font-size: 14px; color: #78350f; line-height: 1.6;">
                            If you need to reschedule, please let us know as soon as possible. We value your time!
                        </p>
                    </div>
                    
                    <div style="background: #fdfaf1; padding: 20px; text-align: center; border-top: 1px solid #fde68a;">
                        <p style="font-size: 12px; color: #b45309; margin: 0;">Stay healthy and see you tomorrow.</p>
                    </div>
                </div>
            </div>
            """
            
            frappe.sendmail(
                recipients=[patient.email],
                subject=subject,
                message=message,
                reference_doctype="Appointment",
                reference_name=apt.name
            )
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Appointment Reminder Error")

def send_weekly_patient_summary():
    """Weekly task to send a professional performance summary to the administrator."""
    try:
        one_week_ago = add_days(today(), -7)
        
        # Analytics Data
        new_patients = frappe.get_all("Patient", 
            filters={"creation": [">=", one_week_ago]},
            fields=["name", "first_name", "last_name"]
        )
        
        completed_treatments = frappe.get_all("Treatment",
            filters={"status": "Completed", "treatment_date": [">=", one_week_ago]},
            fields=["name", "patient", "doctor", "diagnosis"]
        )

        invoices = frappe.get_all("Medical Invoice",
            filters={"creation": [">=", one_week_ago], "status": "Paid"},
            fields=["total_amount"]
        )
        total_revenue = sum([inv.total_amount for inv in invoices])
        
        admin_email = frappe.db.get_value("User", "Administrator", "email") or \
                      frappe.db.get_single_value("System Settings", "email") or \
                      "danduroopak19@gmail.com"
        
        subject = f"HMS Weekly Review: {formatdate(one_week_ago)} - {formatdate(today())}"
        
        # HTML Components for Lists
        patient_items = "".join([f"<li style='margin-bottom: 8px;'>{p.first_name} {p.last_name or ''} <span style='color: #94a3b8; font-size: 12px;'>({p.name})</span></li>" for p in new_patients[:10]])
        if len(new_patients) > 10:
            patient_items += f"<li style='color: #3b82f6;'>...and {len(new_patients)-10} more</li>"

        treatment_items = "".join([f"<li style='margin-bottom: 8px;'>{t.diagnosis} <span style='color: #94a3b8; font-size: 12px;'>({t.patient})</span></li>" for t in completed_treatments[:10]])
        if len(completed_treatments) > 10:
            treatment_items += f"<li style='color: #3b82f6;'>...and {len(completed_treatments)-10} more</li>"

        # Executive Template
        message = f"""
        <div style="background-color: #f1f5f9; padding: 40px 20px; font-family: 'Inter', sans-serif; color: #334155;">
            <div style="max-width: 650px; margin: 0 auto; background: #ffffff; border-radius: 20px; overflow: hidden; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);">
                <div style="background: #0f172a; padding: 40px; color: #ffffff;">
                    <h1 style="margin: 0; font-size: 28px; letter-spacing: -0.025em;">Weekly Performance Report</h1>
                    <p style="margin-top: 10px; color: #94a3b8; font-size: 16px;">{formatdate(one_week_ago)} to {formatdate(today())}</p>
                </div>
                
                <div style="padding: 40px;">
                    <div style="display: flex; justify-content: space-between; gap: 20px; margin-bottom: 40px;">
                        <div style="flex: 1; background: #f8fafc; padding: 20px; border-radius: 12px; text-align: center; border: 1px solid #e2e8f0;">
                            <div style="font-size: 24px; font-weight: 700; color: #3b82f6;">{len(new_patients)}</div>
                            <div style="font-size: 12px; color: #64748b; text-transform: uppercase;">New Patients</div>
                        </div>
                        <div style="flex: 1; background: #f8fafc; padding: 20px; border-radius: 12px; text-align: center; border: 1px solid #e2e8f0;">
                            <div style="font-size: 24px; font-weight: 700; color: #10b981;">{len(completed_treatments)}</div>
                            <div style="font-size: 12px; color: #64748b; text-transform: uppercase;">Treatments</div>
                        </div>
                        <div style="flex: 1; background: #f8fafc; padding: 20px; border-radius: 12px; text-align: center; border: 1px solid #e2e8f0;">
                            <div style="font-size: 20px; font-weight: 700; color: #8b5cf6;">${total_revenue:,.2f}</div>
                            <div style="font-size: 12px; color: #64748b; text-transform: uppercase;">Revenue</div>
                        </div>
                    </div>
                    
                    <div style="margin-bottom: 30px;">
                        <h3 style="font-size: 18px; color: #1e293b; border-bottom: 2px solid #3b82f6; padding-bottom: 8px; margin-bottom: 16px;">New Admissions</h3>
                        <ul style="padding-left: 20px; color: #475569;">
                            {patient_items or "<li>No new patients recorded.</li>"}
                        </ul>
                    </div>
                    
                    <div>
                        <h3 style="font-size: 18px; color: #1e293b; border-bottom: 2px solid #10b981; padding-bottom: 8px; margin-bottom: 16px;">Key Procedures</h3>
                        <ul style="padding-left: 20px; color: #475569;">
                            {treatment_items or "<li>No treatments completed.</li>"}
                        </ul>
                    </div>
                </div>
                
                <div style="background: #f8fafc; padding: 30px; text-align: center; border-top: 1px solid #e2e8f0;">
                    <p style="font-size: 13px; color: #94a3b8;">This is an automated system audit for the HMS administration board.</p>
                </div>
            </div>
        </div>
        """
        
        frappe.sendmail(
            recipients=[admin_email],
            subject=subject,
            message=message
        )
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Weekly Summary Error")
