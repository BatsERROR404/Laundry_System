import json
import os


def load_orders():

    # Check if the JSON file exists     
    if os.path.exists("Laundry_order.json"):

        try:

            with open("Laundry_order.json", "r") as file:

                data = json.load(file)

                if not isinstance(data, list):
                    raise ValueError("Invalid data format")

                # Check the structure of each order
                required_keys = [
                    "customer_name",
                    "customer_id",
                    "order_id",
                    "service",
                    "weight",
                    "price_per_kg",
                    "total"
                ]

                for order in data:

                    if not isinstance(order, dict):
                        raise ValueError("Invalid order format")

                    if not all(key in order for key in required_keys):
                        raise ValueError("Missing order information")

                return data

        # Handle corrupted or invalid JSON files
        except (json.JSONDecodeError, ValueError):

            print("\nWarning: Laundry_order.json contains invalid data.")
            print("Starting with an empty list.")

            return []

    # Handle missing JSON file
    return []


def save_orders(orders):

    # Save orders to JSON file
    with open("Laundry_order.json", "w") as file:

        json.dump(orders, file, indent=4)
