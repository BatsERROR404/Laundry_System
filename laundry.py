SERVICES = [
    "Wash",
    "Dry",
    "Wash and Dry"
]

PRICE_PER_KG = 50


def validate_weight(weight):
    if weight <= 0:
        return False

    if weight > 50:
        return False

    return True


def calculate_total(weight):
    return weight * PRICE_PER_KG


class LaundryOrder:
    def __init__(self, customer_name, customer_id, order_id, service, weight):
        self.customer_name = customer_name
        self.customer_id = customer_id
        self.order_id = order_id
        self.service = service
        self.weight = weight
        self.price_per_kg = PRICE_PER_KG
        self.total = calculate_total(weight)