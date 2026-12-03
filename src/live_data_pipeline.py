
import requests
import json
import os
class Order:
    def __init__(self, order_id, restaurant_name, amount, status):
        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.status = status

    def to_dict(self):
        return {
            "id": self.order_id,
            "name": self.restaurant_name,
            "amount": self.amount,
            "status": self.status
        }

records = []


def fetch_restaurants():
    records.clear()
    url = "https://jsonplaceholder.typicode.com/posts?_limit=10"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            restaurant_names = [
                "Pizza Palace",
                "Burger Point",
                "Spice Garden",
                "Royal Dhaba",
                "Green Leaf Cafe",
                "Urban Bites",
                "The Food Hub",
                "Tasty Treats",
                "Food Junction",
                "Cafe Delight"
            ]

            for item in data:
                order = Order(
                    item["id"],
                    restaurant_names[item["id"] - 1],
                    0,
                    "Available"
                )
                records.append(order)

            print("\nTop 10 Restaurants:")

            for order in records:
                print(order.order_id, "-", order.restaurant_name)

        else:
            print("Error fetching data. Status code:", response.status_code)

    except requests.exceptions.RequestException:
        print("Unable to connect to API. Please try again.")


    
def add_restaurant():
    print("\nAdd New Restaurant")

    while True:
        try:
            order_id = int(input("Enter restaurant ID: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    restaurant_name = input("Enter restaurant name: ")

    while True:
        try:
            amount = float(input("Enter restaurant amount: "))
            break
        except ValueError:
            print("Please enter a valid amount.")

    status = input("Enter status: ")

    order = Order(order_id, restaurant_name, amount, status)
    records.append(order)

    print("Restaurant added successfully!")


def calculate_commission(order):
    if order.amount <= 200:
        return order.amount * 0.10
    elif order.amount <= 500:
        return order.amount * 0.15
    else:
        return order.amount * 0.20


def show_commission():
    if not records:
        print("No restaurant records available. Please choose Option 1 first.")
        return

    print("\nRestaurant Commission Details:")

    commissions = list(map(
        lambda order: (order, calculate_commission(order)),
        records
    ))

    for order, fee in commissions:
        print(order.restaurant_name, "- Commission: Rs.", round(fee, 2))

    print("\nAudit Records (Commission above Rs. 50):")

    audit_records = list(filter(
        lambda item: item[1] > 50,
        commissions
    ))

    for order, fee in audit_records:
        print(order.restaurant_name, "- Commission: Rs.", round(fee, 2))

def save_records():
    try:
        os.makedirs("data/processed", exist_ok=True)

        with open("data/processed/records.json", "w") as file:
            json.dump([order.to_dict() for order in records], file, indent=4)

        print("Records saved successfully!")

    except Exception as e:
        print("Error saving records:", e)


def load_records():
    global records

    try:
        with open("data/processed/records.json", "r") as file:
            data = json.load(file)

        records = []

        for item in data:
            order = Order(
                item["id"],
                item["name"],
                item["amount"],
                item["status"]
            )
            records.append(order)

        print("Records loaded successfully!")

    except FileNotFoundError:
        print("Records file not found.")

    except Exception as e:
        print("Error loading records:", e)



while True:
    print("\n===== FOOD DELIVERY LIVE DATA PIPELINE =====")
    print("1. Fetch and Display Restaurants")
    print("2. Add New Restaurant")
    print("3. Calculate Commission")
    print("4. Save and Load Records")
    print("5. Exit")

    choice = input("Enter your choice: ")
    print("You entered:", repr(choice))

    if choice == "1":
        fetch_restaurants()

    elif choice == "2":
        add_restaurant()

    elif choice == "3":
        print("Testing Option 3")
        show_commission()

    elif choice == "4":
        save_records()
        load_records()

    elif choice == "5":
        print("Thank you for using Food Delivery Pipeline!")
        break

    else:
        print("Invalid choice. Please try again.")
