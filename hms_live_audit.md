# HMS Live Audit

Site verified: `assignment.tech`  
Verification method: live site state via `bench` on the actual site  
Note: browser DOM verification against `http://192.168.1.197:8000/` was not possible from this session because the URL was unreachable.

## Scope of Development

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Develop a system to manage patients, appointments, and treatments | Done | Live doctypes exist on `assignment.tech` | [setup_doctypes.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/setup_doctypes.py), [api.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/api.py) |

## Modules to Develop

| Module | Status | Evidence | Main Files |
|---|---|---|---|
| Patients | Done | Live `Patient` DocType exists | [patient.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/patient/patient.json) |
| Doctors | Done | Live `Doctor` DocType exists | [doctor.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/doctor/doctor.json) |
| Appointments | Done | Live `Appointment` DocType exists | [appointment.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.json) |
| Treatments | Done | Live `Treatment` DocType exists | [treatment.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/treatment/treatment.json) |

## Core Functionalities

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| CRUD operations for patients | Done | Patient records exist on site and portal/API flows are present | [patients.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/patients.html), [api.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/api.py) |
| CRUD operations for doctors | Done | Doctor records and portal/API flows are present | [doctors.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/doctors.html), [api.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/api.py) |
| Appointment scheduling with availability validation | Done | Live Appointment fields include scheduling fields and validation code is present | [appointment.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.py), [appointment.js](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.js) |
| Treatment tracking for patients | Done | Live Treatment records exist and treatment history field is maintained | [treatment.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/treatment/treatment.py), [patient.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/patient/patient.json) |
| Status updates for appointments | Done | Live appointment statuses exist and status-update logic is present | [appointment.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.py), [server_script.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/fixtures/server_script.json) |

## Reports to Develop

| Report | Status | Evidence | Main Files |
|---|---|---|---|
| Patient History Report | Done | Live report exists on `assignment.tech` | [patient_history_report.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/report/patient_history_report/patient_history_report.json), [setup_reports_prints.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/setup_reports_prints.py) |
| Appointment Report | Done | Live report exists on `assignment.tech` | [appointment_report.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/report/appointment_report/appointment_report.json), [setup_reports_prints.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/setup_reports_prints.py) |

## Dashboard Components

| Component | Status | Evidence | Main Files |
|---|---|---|---|
| Total patients | Done | Live Number Card exists | [index.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/index.html), [reports.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/reports.html) |
| Upcoming appointments | Done | Live Number Card exists | [index.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/index.html), [reports.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/reports.html) |
| Completed treatments | Done | Live Number Card exists | [index.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/index.html), [reports.html](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/www/reports.html) |

## Notifications

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Appointment confirmation messages | Done | Live hook registered for `Appointment.after_insert` | [notifications.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/notifications.py), [hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py) |
| Reminders for upcoming visits | Done | Reminder function exists and live schedule is active | [notifications.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/notifications.py), [hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py) |

## Scheduled Jobs

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Daily appointment reminders | Done | Live `Scheduled Job Type` active | [notifications.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/notifications.py), [hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py) |
| Weekly patient summary reports | Done | Live `Scheduled Job Type` active | [notifications.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/notifications.py), [hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py) |

## Print Formats

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Patient report | Done | Live `Patient Report` print format exists | [patient_report.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/print_format/patient_report/patient_report.json), [setup_reports_prints.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/setup_reports_prints.py) |
| Prescription or treatment summary | Done | Live `Treatment Prescription` print format exists | [treatment_prescription.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/print_format/treatment_prescription/treatment_prescription.json), [setup_reports_prints.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/setup_reports_prints.py) |
| Default print format assignment | Done | Live `Property Setter` records exist for `Patient` and `Treatment` | [setup_reports_prints.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/setup_reports_prints.py) |

## Client Script Use Cases

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Validate appointment dates | Done | Client script implemented and live Appointment fields are present | [appointment.js](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.js) |
| Auto-fill doctor details | Done | Client script implemented and live fields exist: `specialization`, `consultation_fee` | [appointment.js](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/doctype/appointment/appointment.js) |

## Server Script Use Cases

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Update appointment status after completion | Done | Live Server Script exists on site | [server_script.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/fixtures/server_script.json) |
| Maintain patient treatment history | Done | Live Server Script exists on site and backfill was run | [server_script.json](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/fixtures/server_script.json), [api.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/assignment_tech/api.py) |

## Use of hooks.py

| Task | Status | Evidence | Main Files |
|---|---|---|---|
| Trigger events on appointment creation | Done | Live `doc_events` includes `Appointment.after_insert` | [hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py) |
| Background jobs for reminders | Done | Live `scheduler_events` includes daily and weekly jobs | [hooks.py](/home/roopak/frappe-bench/apps/assignment_tech/assignment_tech/hooks.py) |

## Sub-task Notes

| Sub-task | Status | Evidence |
|---|---|---|
| Appointment creation hook active | Done | `send_appointment_confirmation` is registered on the live site |
| Reminder scheduler active | Done | `send_appointment_reminders` is active in live scheduler hooks |
| Weekly summary scheduler active | Done | `send_weekly_patient_summary` is active in live scheduler hooks |
| Existing patient treatment summaries backfilled | Done | Backfill executed on `assignment.tech`; `PAT-2026-1` now has summary text |

## Final Result

All requested HMS tasks and sub-tasks are implemented on the live `assignment.tech` site based on direct site verification through `bench`.

## Final Verification Addendum

Verification refreshed: `2026-04-22 15:29:42 IST`

### End-to-End Live Workflow Check

A fresh end-to-end HMS flow was executed on the live site using temporary test records. The following were verified successfully during that run:

- patient creation
- doctor creation
- appointment creation
- appointment conflict validation
- appointment status progression from `Scheduled` to `Completed`
- treatment creation
- patient treatment history update
- automatic medical invoice creation
- patient history report data presence
- appointment report data presence
- dashboard metrics API response
- guest portal APIs for patients, doctors, appointments, treatments, and invoices

### Website Route Verification

The main guest-facing website routes returned `200 OK` during verification:

- `/`
- `/patients`
- `/doctors`
- `/appointments`
- `/treatments`
- `/invoices`
- `/reports`

### Notifications And Scheduler Verification

The live outgoing account and scheduler setup were rechecked on `assignment.tech`.

- default outgoing email account: `danduroopak19@gmail.com`
- scheduler enabled: Yes
- reminder scheduled job present: Yes
- weekly summary scheduled job present: Yes
- email queue processing jobs present: Yes

Live notification verification confirmed:

- appointment confirmation emails are enqueued and later sent
- appointment reminder emails are enqueued and later sent
- weekly summary emails are enqueued and later sent

Note:
During verification, some new queue entries were initially observed as `Not Sent`, but a follow-up queue inspection and worker log check confirmed they were processed successfully by `frappe.email.queue.flush` shortly afterward. This indicates queue delay, not a functional failure in the HMS app logic.

### Cleanup Confirmation

The temporary end-to-end verification records created for live testing were removed after validation, including their directly related email queue entries. Existing site data was left untouched.

Cleaned test records:

- `DOC-2026-77`
- `PAT-2026-78`
- `PAT-2026-79`
- `APT-2026-80`
- `APT-2026-81`
- `TRT-2026-83`
- `INV-2026-84`

### Final Status

The HMS website, backend workflows, reports, dashboard data, print formats, notifications, and scheduled jobs have all been verified live on `assignment.tech`. No blocking HMS functionality issue remained at the end of verification.
