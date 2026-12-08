import requests
import json

url = "https://jsonplaceholder.typicode.com/posts?_limit=5"

response = requests.get(url)

if response.status_code != 200:
    print("API Error: Failed to fetch restaurant records.")
    exit()

restaurants = response.json()
print("Mock Restaurants:")
for restaurant in restaurants:
    print(restaurant["id"], restaurant["title"])

order_amounts = [150, 250, 400, 600, 100, 800]

commissions = list(map(
    lambda amount: amount * (
        0.10 if amount <= 200
        else 0.15 if amount <= 500
        else 0.20
    ),
    order_amounts
))

print("\nOrder Commissions:")
for amount, commission in zip(order_amounts, commissions):
    print(f"Order: Rs {amount}, Commission: Rs {commission}")

with open("data/processed/records.json", "w") as file:
    json.dump(restaurants, file, indent=2)

print("Records saved successfully.")