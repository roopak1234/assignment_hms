import frappe
from frappe.www.printview import get_context as standard_get_context

no_cache = 1

def get_context(context):
    # Ignore permissions so guests can view print formats from the open portal
    frappe.flags.ignore_print_permissions = True
    return standard_get_context(context)
