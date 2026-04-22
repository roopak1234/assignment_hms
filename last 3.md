# HMS Automation Mapping

This file lists the requested use cases and where they are implemented in the project.

## Client Script Use Cases

### Validate appointment dates
- File: [assignment_tech/assignment_tech/doctype/appointment/appointment.js](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.js:1)
- Used in:
  - `validate(frm)` to stop past dates before save
  - `appointment_date(frm)` to correct past dates immediately when the field changes

### Auto-fill doctor details
- File: [assignment_tech/assignment_tech/doctype/appointment/appointment.js](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.js:1)
- Used in:
  - `refresh(frm)` to refill doctor details when opening an existing appointment
  - `doctor(frm)` to fetch and fill `specialization` and `consultation_fee`
  - Helper: `populate_doctor_details(frm)`

## Server Script Use Cases

### Update appointment status after completion
- File: [assignment_tech/fixtures/server_script.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/fixtures/server_script.json:1)
- Script name:
  - `HMS Update Appointment Status After Completion`
- Trigger:
  - `Treatment` DocType
  - `After Save`

### Maintain patient treatment history
- File: [assignment_tech/fixtures/server_script.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/fixtures/server_script.json:1)
- Script name:
  - `HMS Maintain Patient Treatment History`
- Trigger:
  - `Treatment` DocType
  - `After Save`

## Use of hooks.py

### Trigger events on appointment creation
- File: [assignment_tech/hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py:109)
- Hook:
  - `doc_events["Appointment"]["after_insert"]`
- Target function:
  - `assignment_tech.assignment_tech.notifications.send_appointment_confirmation`

### Background jobs for reminders
- File: [assignment_tech/hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py:117)
- Hook:
  - `scheduler_events["daily"]`
- Target function:
  - `assignment_tech.assignment_tech.notifications.send_appointment_reminders`

### Background jobs for weekly summary
- File: [assignment_tech/hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py:121)
- Hook:
  - `scheduler_events["weekly"]`
- Target function:
  - `assignment_tech.assignment_tech.notifications.send_weekly_patient_summary`

## Supporting Python Files

### Notification handlers used by hooks
- File: [assignment_tech/assignment_tech/notifications.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/notifications.py:1)
- Contains:
  - `send_appointment_confirmation`
  - `send_appointment_reminders`
  - `send_weekly_patient_summary`

## Note

The two server-side behaviors also exist in Python in [assignment_tech/assignment_tech/doctype/treatment/treatment.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/treatment/treatment.py:1), but the requested `Server Script Use Cases` are currently implemented through the exported Server Script fixtures file above.
