import frappe

def execute():
    print("--- 1. Checking Doctypes (Modules) ---")
    doctypes = ["Patient", "Doctor", "Appointment", "Treatment"]
    for d in doctypes:
        print(f"Doctype {d}: {frappe.db.exists('DocType', d)}")

    print("\n--- 2. Checking Print Formats ---")
    for pf in ["Patient ID Form", "Treatment Prescription"]:
        print(f"Print Format '{pf}': {frappe.db.exists('Print Format', pf)}")
        
    print("\n--- 3. Checking Reports ---")
    reports = frappe.get_all("Report", filters={"module": "assignment_tech"}, fields=["name"])
    if reports:
        for r in reports:
            print(f"Report: {r.name}")
    else:
        print("No reports found in module assignment_tech.")
    
    # Also look for report by name
    for r_name in ["Patient History Report", "Appointment Report"]:
        print(f"Report by name '{r_name}': {frappe.db.exists('Report', r_name)}")

    print("\n--- 4. Checking Client Scripts ---")
    for cs in frappe.get_all("Client Script", filters={"module": "assignment_tech"}, fields=["name"]):
        print(f"Client Script: {cs.name}")

    print("\n--- 5. Checking Server Scripts ---")
    for ss in frappe.get_all("Server Script", filters={"module": "assignment_tech"}, fields=["name"]):
        print(f"Server Script: {ss.name}")
        
    print("\n--- 6. Checking Workspaces (Dashboard) ---")
    for ws in frappe.get_all("Workspace", filters={"module": "assignment_tech"}, fields=["name", "content"]):
        print(f"Workspace: {ws.name}")
        if 'dashboard' in str(ws.content).lower() or 'chart' in str(ws.content).lower() or 'number card' in str(ws.content).lower() or 'shortcut' in str(ws.content).lower():
             print(f"  -> Contains components.")

    print("\n--- 7. Checking Scheduled Jobs / Hooks ---")
    print("Hooks can be viewed in hooks.py (verified independently).")
