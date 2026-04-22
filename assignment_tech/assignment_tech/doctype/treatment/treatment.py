# Copyright (c) 2026, assignment_tech and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Treatment(Document):
	def on_update(self):
		self.update_appointment_status()
		self.update_patient_treatment_history()
		self.create_medical_invoice()

	def update_appointment_status(self):
		if self.appointment and self.status == "Completed":
			frappe.db.set_value("Appointment", self.appointment, "status", "Completed")

	def update_patient_treatment_history(self):
		if not self.patient:
			return

		treatments = frappe.get_all(
			"Treatment",
			filters={"patient": self.patient},
			fields=["name", "treatment_date", "diagnosis", "status", "doctor"],
			order_by="treatment_date desc, modified desc",
		)

		if self.get("__islocal") and self.treatment_date and self.diagnosis:
			treatments.insert(
				0,
				frappe._dict(
					{
						"name": self.name or "Draft",
						"treatment_date": self.treatment_date,
						"diagnosis": self.diagnosis,
						"status": self.status,
						"doctor": self.doctor,
					}
				),
			)

		summary = "\n".join(
			f"{row.treatment_date}: {row.diagnosis} ({row.status}) - {row.doctor}"
			for row in treatments
			if row.treatment_date and row.diagnosis
		)
		frappe.db.set_value(
			"Patient",
			self.patient,
			"treatment_history_summary",
			summary or None,
			update_modified=False,
		)

	def create_medical_invoice(self):
		if self.status == "Completed":
			# check if invoice already exists
			exists = frappe.db.exists("Medical Invoice", {"treatment": self.name})
			if not exists:
				doctor_fee = frappe.db.get_value("Doctor", self.doctor, "consultation_fee") or 0
				
				invoice = frappe.get_doc({
					"doctype": "Medical Invoice",
					"patient": self.patient,
					"treatment": self.name,
					"consultation_fee": doctor_fee,
					"medicines_amount": 0, # To be filled manually later or derived
					"total_amount": doctor_fee,
					"status": "Unpaid"
				})
				invoice.insert(ignore_permissions=True)
				frappe.msgprint(f"Medical Invoice {invoice.name} created automatically.")
