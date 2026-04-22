import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate

class Appointment(Document):
	def validate(self):
		self.check_doctor_availability()
		self.check_conflicts()

	def check_doctor_availability(self):
		if not self.doctor or not self.appointment_date or not self.appointment_time:
			return
		
		doctor = frappe.get_doc("Doctor", self.doctor)
		
		# Day of Week Check
		if doctor.available_days:
			appointment_day = getdate(self.appointment_date).strftime("%A")
			available_days = doctor.available_days.lower()
			if appointment_day.lower() not in available_days:
				frappe.throw(
					_("Dr. {0} is not available on {1}. Scheduled days: {2}").format(
						doctor.first_name, appointment_day, doctor.available_days
					)
				)

		# Time Range Check
		if doctor.available_from and doctor.available_to:
			# Convert to comparable time objects
			from_time = frappe.utils.get_time(doctor.available_from)
			to_time = frappe.utils.get_time(doctor.available_to)
			appt_time = frappe.utils.get_time(self.appointment_time)

			if not (from_time <= appt_time <= to_time):
				frappe.throw(
					_("Dr. {0} is only available from {1} to {2}. Requested time: {3}").format(
						doctor.first_name, doctor.available_from, doctor.available_to, self.appointment_time
					)
				)

	def check_conflicts(self):
		if not self.doctor or not self.appointment_date or not self.appointment_time:
			return

		# Check for overlapping appointments
		# Exact time match for now (assuming 1 slot per time entry)
		existing_appointment = frappe.db.exists("Appointment", {
			"doctor": self.doctor,
			"appointment_date": self.appointment_date,
			"appointment_time": self.appointment_time,
			"name": ["!=", self.name], # Exclude current record if editing
			"status": ["not in", ["Cancelled"]]
		})

		if existing_appointment:
			frappe.throw(
				_("Dr. {0} already has an appointment at {1} on {2}.").format(
					self.doctor, self.appointment_time, self.appointment_date
				)
			)

	def advance_status(self):
		status_map = {
			"Scheduled": "Arrived",
			"Arrived": "In Consultation",
			"In Consultation": "Completed",
		}

		if self.status not in status_map:
			frappe.throw(_("Status cannot be advanced further from {0}").format(self.status))

		old_status = self.status
		new_status = status_map[self.status]
		self.db_set("status", new_status)
		return {"success": True, "old_status": old_status, "new_status": new_status}


@frappe.whitelist()
def advance_status(name):
	"""Advance an appointment through the website workflow."""
	appointment = frappe.get_doc("Appointment", name)
	return appointment.advance_status()


