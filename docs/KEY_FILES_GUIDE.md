# Key Files Guide

If you want to understand the project quickly, read these files first.

## Start Here

- `hms_live_audit.md`
  Best high-level proof of what is implemented
- `assignment_tech/hooks.py`
  Shows app-level behavior, homepage, events, and schedules
- `assignment_tech/assignment_tech/api.py`
  Shows what data the website pages consume

## Core Business Logic

- `assignment_tech/assignment_tech/doctype/appointment/appointment.py`
  Appointment validation and status workflow
- `assignment_tech/assignment_tech/doctype/treatment/treatment.py`
  Treatment automation and invoice creation
- `assignment_tech/assignment_tech/notifications.py`
  Confirmation, reminder, and weekly summary emails

## Core Data Models

- `assignment_tech/assignment_tech/doctype/patient/patient.json`
- `assignment_tech/assignment_tech/doctype/doctor/doctor.json`
- `assignment_tech/assignment_tech/doctype/appointment/appointment.json`
- `assignment_tech/assignment_tech/doctype/treatment/treatment.json`

Read these when you want to understand field structure.

## Main Frontend Pages

- `assignment_tech/www/index.html`
  Dashboard and modal-driven portal interactions
- `assignment_tech/www/patients.html`
  Patient list UI
- `assignment_tech/www/doctors.html`
  Doctor list UI
- `assignment_tech/www/appointments.html`
  Appointment list and status actions
- `assignment_tech/www/treatments.html`
  Treatment list and print actions
- `assignment_tech/www/reports.html`
  Reporting and analytics UI

## Reporting And Print Output

- `assignment_tech/assignment_tech/report/appointment_report/appointment_report.json`
- `assignment_tech/assignment_tech/report/patient_history_report/patient_history_report.json`
- `assignment_tech/assignment_tech/print_format/patient_report/patient_report.json`
- `assignment_tech/assignment_tech/print_format/treatment_prescription/treatment_prescription.json`

## Setup Files

- `assignment_tech/setup_doctypes.py`
  provisioning logic for domain models
- `assignment_tech/setup_reports_prints.py`
  setup logic for reports and print formats
- `assignment_tech/assignment_tech/patches/post_model_sync/create_hms_dashboard.py`
  dashboard creation and update logic

## Best Practical Reading Path

1. `hms_live_audit.md`
2. `assignment_tech/hooks.py`
3. `assignment_tech/assignment_tech/api.py`
4. `assignment_tech/assignment_tech/doctype/appointment/appointment.py`
5. `assignment_tech/assignment_tech/doctype/treatment/treatment.py`
6. `assignment_tech/www/index.html`
7. the DocType JSON files
8. reports and print formats
