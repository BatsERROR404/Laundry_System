from laundry import LaundryOrder
from Database import Database

db = Database()

order1 = LaundryOrder(
    "Jords Palawit",
    "001",
    "01",
    "Wash",
    5.0
)

db.add_order(vars(order1))

orders = db.view_orders()

for order in orders:
    print(order)

db.close()