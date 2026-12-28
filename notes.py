total_amount = 0
item = "Chai"
amount = 20
print("The price of " + item + " is: ", amount)
total_amount = amount
item = input("Enter the item name: ").strip().title()
amount = float(input("Enter the price: "))
total_amount = total_amount + amount
limit = 170
print(total_amount == limit, total_amount is limit) # True, False -- total_amount is float and limit is int, == compare value, 'is' compare object

#number 0, "", [], None returns False
#20 + 30 --> int.__add__

# set up : before loop, update : inside loop, use it : after the loop