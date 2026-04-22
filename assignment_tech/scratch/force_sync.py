import frappe
from assignment_tech.assignment_tech.api import sync_dashboard

def main():
    frappe.init(site="site1.local")
    frappe.connect()
    try:
        result = sync_dashboard()
        print(result)
        frappe.db.commit()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        frappe.destroy()

if __name__ == "__main__":
    main()
