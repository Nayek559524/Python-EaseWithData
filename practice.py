#first 3 lettets
#item = input("enter item name: ").strip().capitalize()
#print(item[:3])

#show backwords
for n in range(5,0,-1):
    print(n)

#sum of 100
total = 0
for n in range(1,101):
    total += n
print("Sum of 100 numbers is: ", total)

#last 3 elements
amounts = [150,20,500,200]
print(sum(amounts[-3:])/3)

#enumerate, show index and value together
names = ["chai","Lunch", "Coffee"]
for n, name in enumerate(names, start = 1):
    print(n, name)

items = ["Chai","Lunch", "Movie","Groceries"]
sorted_items = sorted(items)
print(sorted_items)
print(", ".join(sorted_items))

items = ["Chai","Lunch", "Movie","Groceries"]
amounts = [50,100,250,200]
print(list(zip(items, amounts)))