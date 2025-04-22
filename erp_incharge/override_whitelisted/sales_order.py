import frappe
from frappe.model.mapper import get_mapped_doc
from frappe import _

@frappe.whitelist()
def make_project(source_name, target_doc=None):
    def set_missing_values(source, target):
        target.project_type = "External"
        # target.project_name = source.name
        
        # Basic field mapping already handled by get_mapped_doc
        
    # First create the project without items
    doc = get_mapped_doc(
        "Sales Order",
        source_name,
        {
            "Sales Order": {
                "doctype": "Project",
                "validation": {"docstatus": ["=", 1]},
                "field_map": {
                    "name": "sales_order",
                    "base_grand_total": "estimated_costing",
                    "net_total": "total_sales_amount",
                },
            },
        },
        target_doc,
        set_missing_values,
        ignore_permissions=False
    )
    
    # Get the source Sales Order document
    so_doc = frappe.get_doc("Sales Order", source_name)
    
    # Get a list of valid fields in the target custom_items table
    # This prevents errors when trying to set non-existent fields
    valid_fields = []
    custom_items_meta = frappe.get_meta("Project Item")
    for field in custom_items_meta.fields:
        valid_fields.append(field.fieldname)
    
    # Exclude standard fields that should not be copied
    exclude_fields = [
        'name', 'owner', 'creation', 'modified', 'modified_by', 
        'parent', 'parentfield', 'parenttype', 'idx', 
        'docstatus', 'doctype'
    ]
    
    # Process items in batches
    all_items = so_doc.items
    
    # Add sales order items to the project
    for so_item in all_items:
        project_item = doc.append("custom_items", {})
        
        # Only copy fields that exist in the target doctype
        for field in so_item.as_dict():
            if field in valid_fields and field not in exclude_fields:
                value = so_item.get(field)
                if value is not None:
                    project_item.set(field, value)
    
    # Set flags to prevent unnecessary validations
    doc.flags.ignore_permissions = True
    
    return doc