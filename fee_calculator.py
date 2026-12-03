
# Food Delivery Fee Calculator

from functools import reduce

restaurants = [
    {"id": 1, "name": "Spice Garden", "amount": 500},
    {"id": 2, "name": "Food Hub", "amount": 1200},
    {"id": 3, "name": "Pizza Palace", "amount": 2500},
    {"id": 4, "name": "Royal Dhaba", "amount": 3500},
    {"id": 5, "name": "Green Leaf Cafe", "amount": 4500},
    {"id": 6, "name": "Burger Point", "amount": 6000}
]

# Function to calculate commission fee
def calculate_fee(amount):
    if amount <= 1000:
        return amount * 0.05
    elif amount <= 3000:
        return amount * 0.08
    else:
        return amount * 0.10

# Calculate fee using map() and lambda
restaurants = list(map(
    lambda r: {**r, "fee": calculate_fee(r["amount"])},
    restaurants
))

print("Restaurant Fee Details:")
for restaurant in restaurants:
    print(restaurant)

# Filter records where fee exceeds 200
high_fee = list(filter(
    lambda r: r["fee"] > 200,
    restaurants
))

print("\nRestaurants with Fee Above 200:")
for restaurant in high_fee:
    print(restaurant)

# Calculate total fee using reduce()
total_fee = reduce(
    lambda total, r: total + r["fee"],
    restaurants,
    0
)

print("\nTotal Commission Fee:", round(total_fee, 2))
