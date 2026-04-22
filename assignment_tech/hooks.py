app_name = "assignment_tech"
app_title = "assignment_tech"
app_publisher = "assignment_tech"
app_description = "assignment_tech"
app_email = "danduroopak19@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "assignment_tech",
# 		"logo": "/assets/assignment_tech/logo.png",
# 		"title": "assignment_tech",
# 		"route": "/assignment_tech",
# 		"has_permission": "assignment_tech.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/assignment_tech/css/assignment_tech.css"
# app_include_js = "/assets/assignment_tech/js/assignment_tech.js"

# include js, css files in header of web template
# web_include_css = "/assets/assignment_tech/css/assignment_tech.css"
# web_include_js = "/assets/assignment_tech/js/assignment_tech.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "assignment_tech/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "assignment_tech/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
home_page = "index"

# website user home page (by Role)
role_home_page = {
	"Administrator": "index",
	"System Manager": "index",
	"Guest": "index"
}

fixtures = [
	{
		"dt": "Server Script",
		"filters": [["module", "=", "assignment_tech"]],
	}
]

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "assignment_tech.utils.jinja_methods",
# 	"filters": "assignment_tech.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "assignment_tech.install.before_install"
# after_install = "assignment_tech.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "assignment_tech.uninstall.before_uninstall"
# after_uninstall = "assignment_tech.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "assignment_tech.utils.before_app_install"
# after_app_install = "assignment_tech.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "assignment_tech.utils.before_app_uninstall"
# after_app_uninstall = "assignment_tech.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "assignment_tech.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Appointment": {
		# Triggered right after a new appointment is created.
		"after_insert": "assignment_tech.assignment_tech.notifications.send_appointment_confirmation"
	}
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	"daily": [
		# Background reminder job for upcoming appointments.
		"assignment_tech.assignment_tech.notifications.send_appointment_reminders"
	],
	"weekly": [
		# Background summary job for patient and treatment activity.
		"assignment_tech.assignment_tech.notifications.send_weekly_patient_summary"
	]
}



# Testing
# -------

# before_tests = "assignment_tech.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "assignment_tech.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "assignment_tech.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["assignment_tech.utils.before_request"]
# after_request = ["assignment_tech.utils.after_request"]

# Job Events
# ----------
# before_job = ["assignment_tech.utils.before_job"]
# after_job = ["assignment_tech.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"assignment_tech.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
