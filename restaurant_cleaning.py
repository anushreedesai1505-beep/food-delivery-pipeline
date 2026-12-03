
# Restaurant Data Cleaning

restaurant_names = [
    "  spice garden  ",
    "THE FOOD HUB",
    "pizza palace",
    "  Royal Dhaba",
    "",
    "12345",
    "green leaf cafe ",
    "BURGER POINT",
    "  urban bites  "
]

amounts = ["Rs 250", "Rs 450.50", "Rs 120", "Rs 300",
           "invalid", "Rs 180", "Rs 75", "Rs 200.50"]

cleaned_names = []
skipped_records = 0

for name in restaurant_names:
    name = name.strip()
    name = name.replace("  ", " ")

    if name == "" or name.isdigit():
        skipped_records += 1
    else:
        name = name.title()
        cleaned_names.append(name)

total_amount = 0

for amount in amounts:
    amount = amount.replace("Rs", "").strip()

    try:
        amount = float(amount)
        total_amount += amount
        print("Running Total:", total_amount)
    except ValueError:
        print("Invalid Amount:", amount)

print("\nCleaned Restaurant Names:", cleaned_names)
print("Total Valid Records:", len(cleaned_names))
print("Total Skipped Records:", skipped_records)
print("Final Running Total:", round(total_amount, 2))


