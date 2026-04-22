import frappe


MODULE_NAME = "assignment_tech"

NUMBER_CARDS = [
	{
		"name": "Total Patients",
		"label": "Total Patients",
		"type": "Custom",
		"method": "assignment_tech.assignment_tech.api.get_total_patients_card",
		"document_type": "Patient",
		"color": "#0891b2",
		"background_color": "#E0F7FA",
	},
	{
		"name": "Upcoming Appointments",
		"label": "Upcoming Appointments",
		"type": "Custom",
		"method": "assignment_tech.assignment_tech.api.get_upcoming_appointments_card",
		"document_type": "Appointment",
		"color": "#2563eb",
		"background_color": "#DBEAFE",
	},
	{
		"name": "Completed Treatments",
		"label": "Completed Treatments",
		"type": "Custom",
		"method": "assignment_tech.assignment_tech.api.get_completed_treatments_card",
		"document_type": "Treatment",
		"color": "#059669",
		"background_color": "#D1FAE5",
	},
]

CHARTS = [
	{
		"name": "HMS Appointment Status Overview",
		"chart_name": "HMS Appointment Status Overview",
		"chart_type": "Group By",
		"document_type": "Appointment",
		"group_by_based_on": "status",
		"group_by_type": "Count",
		"type": "Donut",
		"filters_json": "[]",
		"is_public": 1,
		"is_standard": 0,
		"module": MODULE_NAME,
		"use_report_chart": 0,
		"timeseries": 0,
		"color": "#2563eb",
	},
	{
		"name": "Patient Registration Trend",
		"chart_name": "Patient Registration Trend",
		"chart_type": "Count",
		"document_type": "Patient",
		"based_on": "creation",
		"filters_json": "[]",
		"type": "Line",
		"timeseries": 1,
		"time_interval": "Daily",
		"timespan": "Last Month",
		"is_public": 1,
		"module": MODULE_NAME,
		"color": "#0891b2",
	},
	{
		"name": "Weekly Appointment Load",
		"chart_name": "Weekly Appointment Load",
		"chart_type": "Count",
		"document_type": "Appointment",
		"based_on": "appointment_date",
		"filters_json": "[]",
		"type": "Bar",
		"timeseries": 1,
		"time_interval": "Daily",
		"timespan": "Last Month",
		"is_public": 1,
		"module": MODULE_NAME,
		"color": "#2563eb",
	},
	{
		"name": "Treatment Completion Rate",
		"chart_name": "Treatment Completion Rate",
		"chart_type": "Count",
		"document_type": "Treatment",
		"based_on": "treatment_date",
		"filters_json": '[["Treatment", "status", "=", "Completed"]]',
		"type": "Line",
		"timeseries": 1,
		"time_interval": "Daily",
		"timespan": "Last Month",
		"is_public": 1,
		"module": MODULE_NAME,
		"color": "#059669",
	},
]

DASHBOARD_NAME = "Hospital Operations Dashboard"


def execute():
	if not _required_tables_exist():
		return

	for card_config in NUMBER_CARDS:
		_upsert_number_card(card_config)

	for chart_config in CHARTS:
		_upsert_dashboard_chart(chart_config)

	_upsert_dashboard()
	frappe.db.commit()


def _required_tables_exist():
	return all(
		frappe.db.table_exists(doctype)
		for doctype in ("Number Card", "Dashboard Chart", "Dashboard")
	)


def _upsert_number_card(config):
	doc = (
		frappe.get_doc("Number Card", config["name"])
		if frappe.db.exists("Number Card", config["name"])
		else frappe.new_doc("Number Card")
	)

	doc.update(
		{
			"doctype": "Number Card",
			"name": config["name"],
			"label": config["label"],
			"type": config["type"],
			"method": config["method"],
			"document_type": config["document_type"],
			"is_public": 1,
			"is_standard": 0,
			"module": MODULE_NAME,
			"show_percentage_stats": 0,
			"show_full_number": 1,
			"color": config["color"],
			"background_color": config["background_color"],
		}
	)

	if doc.is_new():
		doc.insert(ignore_permissions=True)
	else:
		doc.save(ignore_permissions=True)


def _upsert_dashboard_chart(config):
	doc = (
		frappe.get_doc("Dashboard Chart", config["name"])
		if frappe.db.exists("Dashboard Chart", config["name"])
		else frappe.new_doc("Dashboard Chart")
	)

	doc.update(config)

	# Ensure currency symbol doesn't appear for non-currency charts
	if config.get("group_by_type") == "Count" or config.get("chart_type") == "Trend":
		doc.y_axis_label = "Total"
		doc.currency = ""

	if doc.is_new():
		doc.insert(ignore_permissions=True)
	else:
		doc.save(ignore_permissions=True)


def _upsert_dashboard():
	doc = (
		frappe.get_doc("Dashboard", DASHBOARD_NAME)
		if frappe.db.exists("Dashboard", DASHBOARD_NAME)
		else frappe.new_doc("Dashboard")
	)

	doc.update(
		{
				"doctype": "Dashboard",
				"dashboard_name": DASHBOARD_NAME,
				"is_default": 0,
				"is_standard": 0,
				"module": MODULE_NAME,
			"chart_options": '{"colors": ["#2563eb", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6"]}',
		}
	)
	doc.set("cards", [])
	doc.set("charts", [])

	# Layout organization: Mix of Full and Half width
	doc.append("charts", {"chart": "HMS Appointment Status Overview", "width": "Full"})
	doc.append("charts", {"chart": "Patient Registration Trend", "width": "Half"})
	doc.append("charts", {"chart": "Treatment Completion Rate", "width": "Half"})
	doc.append("charts", {"chart": "Weekly Appointment Load", "width": "Full"})

	for card in NUMBER_CARDS:
		doc.append("cards", {"card": card["name"]})

	if doc.is_new():
		doc.insert(ignore_permissions=True)
	else:
		doc.save(ignore_permissions=True)
