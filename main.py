total_amount = 0
items = []
prices = []
expenses = []
spent_category = {}
categories = ("Food", "Travel", "Fun", "Other")
#cat_used = set()
category_count={}
budget = float(input("What is your budget: "))

def big_avg_cal():
     costly_expense = max(expenses, key=lambda x: x["amount"])
     max_price = costly_expense["amount"]              
     costly_item = costly_expense["item"]
     avg_cost = total_amount/len(expenses)
     print("Costliest Item: ",costly_item)
     print(f"Highest Cost:    ${max_price:.2f}")
     print(f"Average Cost:    ${avg_cost:.2f}")   

def cal():
     print("*******Expenses**********")
     for expense in expenses:
          print(f"{expense['item']:<10}${expense['amount']:.2f}  {expense['category']}")
     print(f"total expense:   ${total_amount:.2f}")
     if expenses:
          print("-----By category------")
          for expense in expenses:
               category = expense["category"]
               category_count[category] = category_count.get(category,0)+1  
          print(f"{'category':<10}{'count':<10}{'amount':<10}")
          for category, value in spent_category.items():
               print(f"{category:<10}{category_count[category]:<5}{f'${value:.2f}':>11}")
          print("Categories Not Spend: ", ", ".join(sorted(set(categories)-set(spent_category.keys()))))
          big_avg_cal()


def show_buy():
        if buy:
            print(f"{item:<10}${amount:.2f} {category}")
            print(f"total     ${total_amount:.2f}")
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
    elif item in ["Done","None"]:
         buy = False
         cond = False
         show_buy()
         break
    items.append(item)
    amount = float(input("Enter the price: "))
    prices.append(amount)
    category = input("Enter the category name: ").strip().title()
    if category not in categories:
         category = "Other"
    #cat_used.add(category)
    spent_category[category] = spent_category.get(category,0) + amount
    #category_count[category] = category_count.get(category,0) + 1
    expense = {"item" : item, "amount" : amount, "category" : category}
    expenses.append(expense)
    total_amount = total_amount + amount
    if total_amount < budget * 0.8:
        buy = True
        show_buy()
        print("Within Budget..")
        #cond = decision()
        show_cond()
    elif total_amount >= budget * 0.8 and total_amount <= budget:
        buy = True
        show_buy()
        print("Close to Budget..")
        cond = decision()
        show_cond()
    elif total_amount > budget:
        show_buy()
        print("Over Budget..")
        buy = False
        cond = False
        show_buy()