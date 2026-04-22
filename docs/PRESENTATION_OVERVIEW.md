# HMS Presentation Overview

## Project Title

Hospital Management System built on Frappe

## Problem Statement

Hospitals need a simple system to manage:

- patient records
- doctor profiles and availability
- appointment booking and status tracking
- treatment records
- reporting and print-ready outputs
- automated reminders and summary notifications

## Solution Summary

This project delivers a lightweight HMS portal and backend workflow using Frappe. It supports both operational usage and management visibility through dashboards, reports, and notifications.

## Core Modules

- Patient
- Doctor
- Appointment
- Treatment
- Lab Test
- Medical Invoice

## Major Features

- CRUD operations for patients, doctors, appointments, and treatments
- doctor availability validation before appointment confirmation
- appointment conflict detection
- status progression for appointments: `Scheduled -> Arrived -> In Consultation -> Completed`
- automatic patient treatment history summary updates
- automatic invoice creation for completed treatments
- dashboard metrics and appointment analytics
- print formats for patient report and treatment prescription
- email notifications for appointment confirmation and reminders
- weekly admin summary email

## User-Facing Pages

- `/`
  Main HMS dashboard
- `/patients`
  Patient listing and print actions
- `/doctors`
  Doctor directory and availability
- `/appointments`
  Appointment listing and workflow actions
- `/treatments`
  Treatment listing and print actions
- `/reports`
  Analytics and report view

## Technical Highlights

- Custom DocTypes for the hospital domain
- Whitelisted Python APIs used by website pages
- Frappe hooks for event-driven notifications
- scheduled jobs for reminders and weekly summaries
- report and print format setup for business-ready output

## Best Talking Points For Presentation

1. The system is not only CRUD; it includes real workflow logic.
2. Appointment booking checks doctor day and time availability.
3. Treatment completion updates patient history and can create invoices automatically.
4. The project includes both portal UX and backend automation.
5. Reporting, dashboarding, and print outputs make it presentation-ready for real operations.

## Suggested One-Minute Summary

This Hospital Management System centralizes patient, doctor, appointment, and treatment workflows in a single Frappe app. It combines operational modules with validation, status automation, reports, print formats, and scheduled notifications, making it useful both for day-to-day hospital tasks and management oversight.
