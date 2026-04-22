// Copyright (c) 2026, assignment_tech and contributors
// For license information, please see license.txt

frappe.ui.form.on("Medical Invoice", {
	treatment(frm) {
		if(frm.doc.treatment) {
			frappe.db.get_doc('Treatment', frm.doc.treatment).then(doc => {
				if(doc.patient) {
					frm.set_value('patient', doc.patient);
				}
				if(doc.doctor) {
					frappe.db.get_value('Doctor', doc.doctor, 'consultation_fee').then(r => {
						if(r && r.message) {
							frm.set_value('consultation_fee', r.message.consultation_fee || 0);
							frm.trigger('calculate_total');
						}
					});
				}
			});
		}
	},
	consultation_fee(frm) {
		frm.trigger('calculate_total');
	},
	medicines_amount(frm) {
		frm.trigger('calculate_total');
	},
	calculate_total(frm) {
		let const_fee = flt(frm.doc.consultation_fee) || 0;
		let med_amt = flt(frm.doc.medicines_amount) || 0;
		frm.set_value('total_amount', const_fee + med_amt);
	}
});
