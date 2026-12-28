total_amount = 0
item = "Chai"
amount = 20
print("The price of " + item + " is: ", amount)
total_amount = amount
item = input("Enter the item name: ").strip().title()
amount = float(input(" Enter the price: "))
total_amount = total_amount + amount
print(f"{item:<10}${amount:.2f}")
print(f"total:    ${total_amount:.2f}")