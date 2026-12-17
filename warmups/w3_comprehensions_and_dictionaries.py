orders = [
    {"order_id": 1, "region": "Greater Accra", "amount": 100.0, "status": "completed"},
    {"order_id": 2, "region": "Ashanti", "amount": 50.0, "status": "pending"},
    {"order_id": 3, "region": "Greater Accra", "amount": 70.0, "status": "completed"},
    {"order_id": 4, "region": "Northern", "amount": 30.0, "status": "pending"}
]
# (a) Ids of completed orders
completed_ids = [order["order_id"] for order in orders if order["status"] == "completed"]
print(completed_ids)

# (b) Total amount per region.
# For each region, it adds up the amount of that region's orders and stores the total under the region's name.
totals = {region: sum(order["amount"] for order in orders if order["region"] == region) for region in {order["region"] for order in orders}}
print(totals)

# (c) Regions with pending orders.
pending_regions = {order["region"] for order in orders if order["status"] == "pending"}
print(pending_regions)