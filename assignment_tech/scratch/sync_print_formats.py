"""
Sync script: Upserts the Patient ID Form and Treatment Prescription print formats
from their JSON definitions into the live database, then verifies them.
Run with: bench --site assignment.tech execute assignment_tech.scratch.sync_print_formats.run
"""
from __future__ import unicode_literals
import frappe
import json
import os

def run():
    print("=" * 60)
    print("HMS Print Format Sync")
    print("=" * 60)

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pf_dir = os.path.join(base, "assignment_tech", "print_format")

    formats = [
        {
            "dir": "patient_id_form",
            "json_file": "patient_id_form.json",
            "name": "Patient ID Form"
        },
        {
            "dir": "treatment_prescription",
            "json_file": "treatment_prescription.json",
            "name": "Treatment Prescription"
        }
    ]

    for pf in formats:
        json_path = os.path.join(pf_dir, pf["dir"], pf["json_file"])
        print(f"\n--- Processing: {pf['name']} ---")
        print(f"    JSON path: {json_path}")

        if not os.path.exists(json_path):
            print(f"    ERROR: JSON file not found!")
            continue

        with open(json_path, "r") as f:
            data = json.load(f)

        html_content = data.get("html", "")
        print(f"    HTML length: {len(html_content)} chars")

        if frappe.db.exists("Print Format", pf["name"]):
            # Update existing
            doc = frappe.get_doc("Print Format", pf["name"])
            doc.html = html_content
            doc.custom_format = 1
            doc.format_data = data.get("format_data", "[]")
            doc.print_format_type = data.get("print_format_type", "Jinja")
            doc.doc_type = data.get("doc_type")
            doc.module = data.get("module", "assignment_tech")
            doc.standard = data.get("standard", "Yes")
            doc.disabled = 0
            doc.save(ignore_permissions=True)
            print(f"    UPDATED in database")
        else:
            # Create new
            doc = frappe.get_doc({
                "doctype": "Print Format",
                "name": pf["name"],
                "doc_type": data.get("doc_type"),
                "module": data.get("module", "assignment_tech"),
                "standard": data.get("standard", "Yes"),
                "custom_format": 1,
                "format_data": data.get("format_data", "[]"),
                "print_format_type": data.get("print_format_type", "Jinja"),
                "html": html_content
            })
            doc.insert(ignore_permissions=True)
            print(f"    CREATED in database")

        # Verify
        saved = frappe.get_doc("Print Format", pf["name"])
        print(f"    Verified: doc_type={saved.doc_type}, custom_format={saved.custom_format}")
        print(f"    HTML saved: {len(saved.html or '')} chars")
        print(f"    Disabled: {saved.disabled}")

    frappe.db.commit()

    # Also ensure the Patient Report format exists (from setup_reports_prints)
    if not frappe.db.exists("Print Format", "Patient Report"):
        print("\n--- Patient Report print format missing, creating from setup ---")
        from assignment_tech.setup_reports_prints import create_reports_and_prints
        create_reports_and_prints()
    
    # Final summary
    print("\n" + "=" * 60)
    print("SYNC SUMMARY")
    print("=" * 60)
    all_pfs = frappe.get_all("Print Format", 
        filters={"module": "assignment_tech"},
        fields=["name", "doc_type", "disabled", "custom_format", "standard"]
    )
    for pf in all_pfs:
        print(f"  {pf.name:30s} | {pf.doc_type:12s} | disabled={pf.disabled} | custom={pf.custom_format} | std={pf.standard}")
    
    print(f"\nTotal HMS print formats: {len(all_pfs)}")
    print("Sync complete!")
