# Architecture Flow

This file explains how the HMS app works end to end.

## 1. Data Layer

The core hospital data is modeled as Frappe DocTypes:

- Patient
- Doctor
- Appointment
- Treatment
- Lab Test
- Medical Invoice

Each DocType stores schema in a JSON file and behavior in Python and optional JavaScript files.

## 2. User Interface Layer

The project uses website pages under `assignment_tech/www/` for the hospital-facing portal.

Examples:

- dashboard page from `www/index.html`
- listing pages from `www/patients.html`, `www/doctors.html`, `www/appointments.html`, `www/treatments.html`
- analytics page from `www/reports.html`

These pages use `frappe.call(...)` to fetch data from custom backend APIs.

## 3. API Layer

The main bridge between frontend pages and the database is:

- `assignment_tech/assignment_tech/api.py`

Responsibilities:

- return patient, doctor, appointment, and treatment lists
- provide dashboard counters
- provide appointment analytics
- provide patient history timeline
- provide print format choices

## 4. Validation Layer

Appointment validation happens in:

- `assignment_tech/assignment_tech/doctype/appointment/appointment.py`

Main checks:

- doctor is available on the selected weekday
- appointment time falls within doctor working hours
- the same doctor is not double-booked at the same time

## 5. Workflow Automation

Treatment automation happens in:

- `assignment_tech/assignment_tech/doctype/treatment/treatment.py`

When a treatment is updated or completed, the system can:

- mark the linked appointment as completed
- rebuild the patient treatment history summary
- create a medical invoice

## 6. Event Hooks

Global event registration happens in:

- `assignment_tech/hooks.py`

Current app behavior includes:

- `Appointment.after_insert` sends confirmation email
- daily scheduler sends appointment reminders
- weekly scheduler sends administrator summary

## 7. Notifications

Notification logic lives in:

- `assignment_tech/assignment_tech/notifications.py`

There are three main communication flows:

- confirmation after appointment creation
- reminder before appointment date
- weekly management summary

## 8. Reporting Layer

Reports are defined in:

- `assignment_tech/assignment_tech/report/`

These support analytics and record review without opening each transaction one by one.

## 9. Print Layer

Printable outputs are defined in:

- `assignment_tech/assignment_tech/print_format/`

This makes the system presentation-ready and closer to real hospital usage.

## 10. End-To-End Example

Here is one complete flow:

1. user books an appointment from the system
2. appointment validation checks doctor availability and conflicts
3. appointment record is saved
4. `after_insert` hook sends confirmation email
5. appointment appears in dashboard and appointment list
6. doctor consultation leads to a treatment record
7. treatment completion updates patient summary and may generate invoice
8. reports and dashboards reflect the new operational state
