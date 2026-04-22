import frappe
from assignment_tech.assignment_tech.patches.post_model_sync.create_hms_dashboard import execute

if __name__ == "__main__":
    execute()
    print("Dashboard Sync Successful")
