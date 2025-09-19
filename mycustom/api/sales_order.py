import frappe

@frappe.whitelist()
def get_express_sales_orders():
    return frappe.get_all(
        "Sales Order",
        filters={"custom_custom_delivery_preference": "Express"},
        fields=["name", "customer", "delivery_date", "status"]
    )
