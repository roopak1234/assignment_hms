// Copyright (c) 2026, assignment_tech and contributors
// For license information, please see license.txt

frappe.ui.form.on("Appointment", {
	refresh(frm) {
		if (frm.doc.doctor) {
			populate_doctor_details(frm);
		}
	},
	validate(frm) {
		validate_appointment_date(frm);
	},
	appointment_date(frm) {
		validate_appointment_date(frm);
	},
	doctor(frm) {
		if (frm.doc.doctor) {
			populate_doctor_details(frm);
		} else {
			clear_doctor_details(frm);
		}
	},
	appointment_time(frm) {
		validate_appointment_time(frm);
	},
});

function validate_appointment_date(frm) {
	if (!frm.doc.appointment_date) {
		return;
	}

	if (frm.doc.appointment_date < frappe.datetime.get_today()) {
		frappe.show_alert(
			{ message: __("Appointment Date cannot be in the past."), indicator: "orange" },
			5
		);
		frm.set_value("appointment_date", frappe.datetime.get_today());
	}
}

function populate_doctor_details(frm) {
	frappe.db.get_doc("Doctor", frm.doc.doctor).then((doc) => {
		frm.set_value("specialization", doc.specialization || "");
		frm.set_value("consultation_fee", doc.consultation_fee || 0);

		if (doc.available_days) {
			frappe.show_alert(
				{
					message: __(
						"Doctor available: {0} ({1} to {2})",
						[doc.available_days, doc.available_from || "-", doc.available_to || "-"]
					),
					indicator: "blue",
				},
				5
			);
		}
	});
}

function clear_doctor_details(frm) {
	frm.set_value("specialization", "");
	frm.set_value("consultation_fee", 0);
}

function validate_appointment_time(frm) {
	if (!(frm.doc.doctor && frm.doc.appointment_time)) {
		return;
	}

	frappe.db.get_doc("Doctor", frm.doc.doctor).then((doc) => {
		if (doc.available_from && doc.available_to) {
			const appointmentTime = frm.doc.appointment_time;
			if (appointmentTime < doc.available_from || appointmentTime > doc.available_to) {
				frappe.msgprint({
					title: __("Outside Availability"),
					message: __("Dr. {0} is only available between {1} and {2}.", [
						doc.first_name,
						doc.available_from,
						doc.available_to,
					]),
					indicator: "orange",
				});
				frm.set_value("appointment_time", "");
			}
		}
	});
}
