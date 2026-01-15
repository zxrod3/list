import random
import json

def generate_random_numbers(count, lower_bound, upper_bound):
    return [random.randint(lower_bound, upper_bound) for _ in range(count)]

def name_item():
    return input("\nEnter the name of the item you want to track: ")

def item_price():
    while True:
        try:
            price = float(input("Enter the price of the item: "))
            return "$" + str(price)
        except ValueError:
            print("Invalid input. Please enter a numerical price.")

def get_full_item_data():
    """Collects all data for a single item and returns a dictionary."""
    name = name_item()
    price = item_price()
    sku = "".join(map(str, generate_random_numbers(5, 1, 100))) # Generate a random SKU
    
    return {
        "name": name,
        "price": price,
        "sku": sku
    }

# --- Main Program ---
print("Welcome to the Item Tracker!")
all_items = []

while True:
    # 1. Get item data
    item_info = get_full_item_data()
    
    # 2. Add to our list
    all_items.append(item_info)
    print(f"Added: {item_info['name']}\nSKU: {item_info['sku']}\nPrice: {item_info['price']}")
    
    # 3. Ask to continue
    repeat = input("\nWould you like to add another item? (y/n): ").lower()
    if repeat != 'y':
        break

# --- Saving the Data ---
print(f"\nSummary: You tracked {len(all_items)} items.")
print("Here is the list of all items tracked:")
for item in all_items:
    print(f"- {item['name']} (SKU: {item['sku']}, Price: {item['price']})")

# Save to a JSON file (easy to read and load back into Python later)
with open("inventory.json", "w") as f:
    json.dump(all_items, f, indent=4)

print("Inventory saved to 'inventory.json'!")