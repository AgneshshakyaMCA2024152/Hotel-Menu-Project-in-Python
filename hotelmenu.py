# Hotel Menu Project in Python

# Menu (item: price)
menu = {
    1: ["Tea", 15],
    2: ["Coffee", 20],
    3: ["Samosa", 25],
    4: ["Sandwich", 50],
    5: ["Burger", 70],
    6: ["Pizza", 120],
    7: ["Pasta", 90],
    8: ["Cold Drink", 30],
    9: ["Ice Cream", 40]
}

print("========= Welcome to Python Hotel =========")
print("Here is our Menu:")
print("-------------------------------------------")

for key, value in menu.items():
    print(f"{key}. {value[0]} - ₹{value[1]}")

print("-------------------------------------------")

order_list = []
total = 0

while True:
    choice = input("Enter item number to order (or 'q' to quit): ")

    if choice.lower() == 'q':
        break
    elif choice.isdigit() and int(choice) in menu:
        quantity = int(input("Enter quantity: "))
        item = menu[int(choice)]
        order_list.append((item[0], item[1], quantity))
        total += item[1] * quantity
        print(f"Added {quantity} x {item[0]} = ₹{item[1] * quantity}")
    else:
        print(" Invalid choice, try again!")

# Bill summary
print("\n========= Bill Summary =========")
for item, price, qty in order_list:
    print(f"{item} x {qty} = ₹{price * qty}")

print("-------------------------------------------")
print(f"Total Bill = ₹{total}")

# Add GST (5%)
gst = total * 0.05
grand_total = total + gst
print(f"GST (5%) = ₹{gst:.2f}")
print(f"Grand Total = ₹{grand_total:.2f}")
print("========= Thank you! Visit Again =========")
