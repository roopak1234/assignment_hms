// Copyright (c) 2026, assignment_tech and contributors
// For license information, please see license.txt

frappe.ui.form.on("Treatment", {
	refresh(frm) {

	},
    appointment(frm) {
        if(frm.doc.appointment) {
            frappe.db.get_doc('Appointment', frm.doc.appointment).then(doc => {
                if(doc.doctor) {
                    frm.set_value('doctor', doc.doctor);
                }
                if(doc.patient) {
                    frm.set_value('patient', doc.patient);
                }
                if(doc.appointment_date) {
                    frm.set_value('treatment_date', doc.appointment_date);
                }
            });
        }
    }
});
