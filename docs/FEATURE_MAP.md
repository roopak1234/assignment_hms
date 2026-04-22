# Feature Map

This file connects business requirements to the main implementation areas.

## Domain Modules

- Patients
  Implemented through `Patient` DocType and website page
- Doctors
  Implemented through `Doctor` DocType and website page
- Appointments
  Implemented through `Appointment` DocType, validations, and website workflow
- Treatments
  Implemented through `Treatment` DocType and automation logic

## Workflow Features

- appointment scheduling
  `assignment_tech/assignment_tech/doctype/appointment/appointment.py`
- appointment status advancement
  `assignment_tech/assignment_tech/doctype/appointment/appointment.py`
- treatment-side automation
  `assignment_tech/assignment_tech/doctype/treatment/treatment.py`

## Website And Portal Features

- dashboard
  `assignment_tech/www/index.html`
- patients page
  `assignment_tech/www/patients.html`
- doctors page
  `assignment_tech/www/doctors.html`
- appointments page
  `assignment_tech/www/appointments.html`
- treatments page
  `assignment_tech/www/treatments.html`
- reports page
  `assignment_tech/www/reports.html`

## API Layer

- portal data fetch methods
- dashboard metrics
- patient history timeline
- print format listing

Main file:

- `assignment_tech/assignment_tech/api.py`

## Notifications And Background Jobs

- appointment confirmation email
- daily reminder email
- weekly summary email

Main files:

- `assignment_tech/assignment_tech/notifications.py`
- `assignment_tech/hooks.py`

## Reports And Prints

- appointment report
- appointment status report
- patient history report
- patient report print format
- treatment prescription print format

Main folders:

- `assignment_tech/assignment_tech/report/`
- `assignment_tech/assignment_tech/print_format/`

## Setup And Provisioning

- DocType setup helpers
- dashboard setup
- report and print setup

Main files:

- `assignment_tech/setup_doctypes.py`
- `assignment_tech/setup_reports_prints.py`
- `assignment_tech/assignment_tech/patches/post_model_sync/create_hms_dashboard.py`
