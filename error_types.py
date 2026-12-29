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
#syntax error : 1_item = "chain" -- variable name starts with number, if amount = 100: -- need '=='
#name error : print(item_name) -- item_name variable not initialized before print
#type error : total_amount = total_amount + amount -- in case amount type not converted to float
#value error : int("item")/int(45.8) -- can not convert string to int or float to int 
#index error : item(0:10) -- (10-1)th position does not exists
#ZeroDivisionError : print(10/0)
#AttributeError : date(18, "Dec", 2026), date.append(10) -- append does not exists in tuple 