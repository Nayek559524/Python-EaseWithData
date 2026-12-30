total_amount = 0
final_amount = 0
#items = []
#prices = []
expenses = []
categories = ("Food", "Travel", "Fun", "Other")
cat_used = set()
budget = float(input("What is your budget: "))

def big_avg_cal():
     max_price = max(prices)
     position = prices.index(max_price)               
     costly_item = items[position]
     avg_cost = sum(prices)/len(expenses)
     print("Costliest Item: ",costly_item)
     print(f"Highest Cost:    ${max_price:.2f}")
     print(f"Average Cost:    ${avg_cost:.2f}")
          

def cal():
     print("*******Expenses**********")
     for expense in expenses:
          print(f"{expense['item']:<10}${expense['amount']:.2f}  {expense['category']}")
     print(f"total expense:   ${final_amount:.2f}")
     #print(f"total expense:   ${sum(expenses.values()):.2f}")
     print("Categories Spend: ", ", ".join(sorted(cat_used)))
     print("Categories Not Spend: ", ", ".join(sorted(set(categories)-cat_used)))
     big_avg_cal()


def show_buy():
        if buy:
            print(f"{item:<10}${amount:.2f} {category}")
            print(f"total     ${final_amount:.2f}")
        else:
            cal()

def show_cond():
        if not cond: # End of shooping
            cal()
        else:
            pass

def shopping_done():
     shopping: str = input("Do you want to continue your shopping (Y/N): ")
     return shopping

def decision():
     shopping = shopping_done()
     if str.upper(shopping) == 'N':
          cond = False
     else:
          cond = True
     return cond
     

cond = True
while cond:
    item = input("Enter the item name: ").strip().title()
    if item == "":
         continue
    elif item == "Done":
         break
    #items.append(item)
    amount = float(input("Enter the price: "))
    #prices.append(amount)
    category = input("Enter the category name: ").strip().title()
    if category not in categories:
         category = "Other"
    cat_used.add(category)
    expense = {"item" : item, "amount" : amount, "category" : category}
    expenses.append(expense)
    total_amount = total_amount + amount
    if total_amount < budget * 0.8:
        final_amount = total_amount
        buy = True
        show_buy()
        print("Within Budget..")
        cond = decision()
        show_cond()
    elif total_amount >= budget * 0.8 and total_amount <= budget:
        final_amount = total_amount
        buy = True
        show_buy()
        print("Close to Budget..")
        cond = decision()
        show_cond()
    elif total_amount > budget:
        final_amount = total_amount
        show_buy()
        print("Over Budget..")
        buy = False
        cond = False
        show_buy()