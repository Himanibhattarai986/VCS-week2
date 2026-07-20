Stores = []
UnitsConsumed = []
Amounts = []

for i in range(1, 5):
    store = input(f"Store {i} name: ")
    units = float(input(f"Units consumed: "))
    Stores.append(store)
    UnitsConsumed.append(units)

for units in UnitsConsumed:
    if units <= 50:
        amount = 250
    elif units <= 70:
        amount = 350
    elif units <= 100:
        amount = 500
    elif units <= 150:
        amount = 750
    elif units <= 200:
        amount = 1000
    else:
        amount = 1500
    Amounts.append(amount)

print("\n--- ELECTRICITY BILL ---")
print(f"{'Store':<20} {'Units':<10} {'Amount (Rs.)':<15} {'Message'}")
print("-" * 65)

for i in range(4):
    message = f"Please pay Rs. {Amounts[i]} by due date."
    print(f"{Stores[i]:<20} {UnitsConsumed[i]:<10.1f} {Amounts[i]:<15} {message}")

print("-" * 65)
print(f"Total Collection: Rs. {sum(Amounts)}")
