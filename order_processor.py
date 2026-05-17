"""
Elise Osmun
IS 303 - A03

Order Processor
This program processes a batch of customer orders and produces a report.

Inputs:
- Number of orders (int)
- For each order: Item name (string), Cost (float), Status (string: 'shipped' or 'pending')

Processes:
- Collect order data into a list of dictionaries
- Accumulator: Calculate total revenue
- Max: Find the largest order by cost
- Filter: Count how many orders are 'shipped'
- Filter: Build a list of orders over $10,000

Outputs:
- Summary of total revenue
- The name of the largest order
- Number of completed orders
- List of high-value orders
"""

num_orders = int(input("How many orders would you like to process? "))
orders = []

for i in range(num_orders):
    print(f"Order #{i+1}")
    name = input("Item name: ")
    cost = float(input("Cost: "))
    status = input("Status (complete/in progress/planned): ").lower()
    orders.append({"name": name, "cost": cost, "status": status})

print("Items processed!")

total_revenue = 0
for order in orders:
    total_revenue += order["cost"]

largest_order = orders[0]
for order in orders:
    if order["cost"] > largest_order["cost"]:
        largest_order = order

orders_completed = 0
for order in orders:
   if order["status"] == "complete":
        orders_completed += 1

high_value_items = []
for order in orders:
    if order["cost"] > 10000:
        high_value_items.append(order["name"])

print(f"\nSummary:"\
      f"\nTotal Revenue: ${total_revenue: .2f}"\
        f"\nLargest Order: {largest_order['name']}"\
        f"\nNumber of Completed Orders: {orders_completed}"\
        f"\nHigh-Value Orders: {high_value_items}"
        )