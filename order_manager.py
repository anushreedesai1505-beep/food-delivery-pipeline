
# Food Delivery Record Manager

import json

class Order:
    def __init__(self, order_id, restaurant_name, amount,
                 delivery_time_minutes, is_delivered):

        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.delivery_time_minutes = delivery_time_minutes
        self.is_delivered = is_delivered

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "restaurant_name": self.restaurant_name,
            "amount": self.amount,
            "delivery_time_minutes": self.delivery_time_minutes,
            "is_delivered": self.is_delivered
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["order_id"],
            data["restaurant_name"],
            data["amount"],
            data["delivery_time_minutes"],
            data["is_delivered"]
        )


# Create sample orders
orders = [
    Order(101, "Spice Garden", 500, 30, True),
    Order(102, "Food Hub", 750, 40, False),
    Order(103, "Pizza Palace", 1200, 25, True)
]

# Save orders into JSON file
try:
    with open("orders.json", "w") as file:
        json.dump([order.to_dict() for order in orders], file, indent=4)

    print("Orders saved successfully!")

except (OSError, TypeError) as e:
    print("Error while saving orders:", e)


# Load orders from JSON file
try:
    with open("orders.json", "r") as file:
        data = json.load(file)

    loaded_orders = [Order.from_dict(item) for item in data]

    print("\nLoaded Orders:")
    for order in loaded_orders:
        print(order.to_dict())

except FileNotFoundError:
    print("Error: JSON file not found.")

except (json.JSONDecodeError, KeyError, TypeError) as e:
    print("Error while loading orders:", e)

except OSError as e:
    print("File error:", e)
