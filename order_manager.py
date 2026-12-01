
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


# Function to save records
def save_records(records, filepath):
    try:
        with open(filepath, "w") as file:
            json.dump([record.to_dict() for record in records],
                      file, indent=4)

        print("Records saved successfully!")

    except Exception as e:
        print("Error while saving records:", e)

    finally:
        print("Operation complete")


# Function to load records
def load_records(filepath):
    try:
        with open(filepath, "r") as file:
            data = json.load(file)

        records = [Order.from_dict(item) for item in data]
        print("Records loaded successfully!")
        return records

    except FileNotFoundError:
        print("File not found. Returning empty list.")
        return []

    except Exception as e:
        print("Error while loading records:", e)
        return []

    finally:
        print("Operation complete")


# Create sample orders
orders = [
    Order(101, "Spice Garden", 500, 30, True),
    Order(102, "Food Hub", 750, 40, False),
    Order(103, "Pizza Palace", 1200, 25, True)
]

# JSON file path
filepath = "data/processed/records.json"

# Save records
save_records(orders, filepath)

# Load records
loaded_orders = load_records(filepath)

print("\nLoaded Order Records:")
for order in loaded_orders:
    print(order.to_dict())

