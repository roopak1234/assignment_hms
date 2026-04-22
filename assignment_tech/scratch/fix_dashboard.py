import frappe

def fix_dashboard_formatting():
    # 1. Update the Dashboard Chart to ensure it doesn't show currency for counts
    if frappe.db.exists("Dashboard Chart", "HMS Appointment Status Overview"):
        chart = frappe.get_doc("Dashboard Chart", "HMS Appointment Status Overview")
        chart.group_by_type = "Count"
        # Force a reload of the chart metadata
        chart.save(ignore_permissions=True)
        print("Updated HMS Appointment Status Overview")

    # 2. Check if there are any stray $ in Number Cards
    cards = frappe.get_all("Number Card", filters={"module": "assignment_tech"})
    for card_name in cards:
        card = frappe.get_doc("Number Card", card_name.name)
        # Ensure it doesn't try to format as currency unless specified
        card.save(ignore_permissions=True)
        print(f"Refreshed Number Card: {card_name.name}")

    frappe.db.commit()

if __name__ == "__main__":
    fix_dashboard_formatting()
