import frappe
from frappe.model.mapper import get_mapped_doc
from frappe import _

@frappe.whitelist()
def make_project(source_name, target_doc=None):
    def postprocess(source, doc):
        doc.project_type = "External"
        doc.project_name = source.name
        
        # Get the source Sales Order document
        so_doc = frappe.get_doc("Sales Order", source_name)
        
        # Copy items from Sales Order to Project
        for so_item in so_doc.items:
            project_item = doc.append("custom_items", {})
            
            # Get all fields from the source item
            fields_dict = so_item.as_dict()
            
            # Copy all available fields from Sales Order Item to Project Item
            for field in fields_dict:
                if hasattr(project_item, field) and field not in ['name', 'owner', 'creation', 'modified', 'modified_by', 'parent', 'parentfield', 'parenttype', 'idx', 'docstatus', 'doctype']:
                    project_item.set(field, fields_dict[field])

            # Include these specific fields that are commonly used
            field_mappings = {
                "item_code": "item_code",
                "item_name": "item_name",
                "description": "description",
                "qty": "qty",
                "uom": "uom",
                "rate": "rate",
                "amount": "amount",
                "warehouse": "warehouse",
                "brand": "brand",
                "item_group": "item_group",
                "delivery_date": "delivery_date",
                "discount_percentage": "discount_percentage",
                "discount_amount": "discount_amount",
                "base_rate": "base_rate",
                "base_amount": "base_amount",
                "net_rate": "net_rate",
                "net_amount": "net_amount",
                "valuation_rate": "valuation_rate",
                "gross_profit": "gross_profit",
                "weight_per_unit": "weight_per_unit",
                "total_weight": "total_weight",
                "weight_uom": "weight_uom",
                "conversion_factor": "conversion_factor",
                "stock_uom": "stock_uom",
                "stock_qty": "stock_qty",
                "price_list_rate": "price_list_rate",
                "against_blanket_order": "against_blanket_order",
                "blanket_order": "blanket_order",
                "blanket_order_rate": "blanket_order_rate",
                "bom_no": "bom_no",
                "projected_qty": "projected_qty",
                "actual_qty": "actual_qty",
                "ordered_qty": "ordered_qty",
                "planned_qty": "planned_qty",
                "work_order_qty": "work_order_qty",
                "delivered_qty": "delivered_qty",
                "produced_qty": "produced_qty",
                "returned_qty": "returned_qty",
                "cost_center": "cost_center",
                "project": "project",
                "expense_account": "expense_account",
                "income_account": "income_account",
                # Add any additional custom fields here
            }

            # Apply specific field mappings
            for source_field, target_field in field_mappings.items():
                if hasattr(project_item, target_field) and hasattr(so_item, source_field):
                    value = so_item.get(source_field)
                    if value is not None:
                        project_item.set(target_field, value)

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
        postprocess,
    )

    return doc