# Project Structure

This is the high-level repository structure and what each part is responsible for.

## Root Level

- `README.md`
  Base installation and contribution notes
- `hms_live_audit.md`
  Implementation verification summary for the HMS scope
- `pyproject.toml`
  Python project configuration
- `docs/`
  Presentation and structure help

## App Package

- `assignment_tech/hooks.py`
  Global app configuration, website homepage, fixtures, doc events, scheduler events
- `assignment_tech/modules.txt`
  App module registration
- `assignment_tech/setup_doctypes.py`
  Utility setup for creating or provisioning DocTypes
- `assignment_tech/setup_reports_prints.py`
  Utility setup for reports and print formats

## Business Logic Package

Path:

- `assignment_tech/assignment_tech/`

Important files:

- `api.py`
  Whitelisted methods used by website pages and metrics
- `notifications.py`
  Email notifications and scheduled summary logic

## DocTypes

Path:

- `assignment_tech/assignment_tech/doctype/`

Contained modules:

- `patient/`
- `doctor/`
- `appointment/`
- `treatment/`
- `lab_test/`
- `medical_invoice/`

Typical file pattern inside each DocType folder:

- `*.json`
  schema and fields
- `*.py`
  server-side logic
- `*.js`
  client-side form logic
- `test_*.py`
  unit tests

## Reports

Path:

- `assignment_tech/assignment_tech/report/`

Includes:

- `patient_history_report/`
- `appointment_report/`
- `appointment_status_report/`

## Print Formats

Path:

- `assignment_tech/assignment_tech/print_format/`

Includes:

- `patient_id_form/`
- `patient_report/`
- `treatment_prescription/`

## Website Pages

Path:

- `assignment_tech/www/`

Purpose:

- custom web pages for dashboard and hospital modules

Key files:

- `index.html`
- `patients.html`
- `doctors.html`
- `appointments.html`
- `treatments.html`
- `reports.html`

## Fixtures

Path:

- `assignment_tech/fixtures/`

Purpose:

- exported Frappe fixtures such as Server Script records

## Patches

Path:

- `assignment_tech/assignment_tech/patches/`

Purpose:

- data or system update routines after model sync

Important patch:

- `post_model_sync/create_hms_dashboard.py`

## Scratch Utilities

Path:

- `assignment_tech/scratch/`

Purpose:

- helper scripts used during verification, notification testing, syncing, and diagnostics

Use these as reference tools, not as the main application flow.
