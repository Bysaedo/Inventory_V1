#Menu file
import sqlite3
from datetime import date

from database import(create_tables,add_item,get_stock,list_items,place_order,record_delivery,low_stock,inventory_value,stock_by_category,most_ordered)

def ask_int(prompt):
  while True:
    text=input(prompt)
    try:
      return int(text)
    except ValueError:
      print("Please enter a whole number")

def ask_float(prompt):
  while True:
    text=input(prompt)
    try:
      return float(text)
    except ValueError:
      print("Please enter a number with two decimals")

#Handlers

#Display a table with all the items name, category,quantity and price
def menu_list_items(db):
  items=list_items(db)
  if len(items)==0:
    print("No items yet")
  else:
    print(f"{'Name':<12}{'Category':<12}{'Qty':>5}    Price")
    print("-"*37)
    for name, category,quantity,price in items:
      print(f"{name:<12}{category:<12}{quantity:>5}    ${price:.2f}")

#Adds a new item
def menu_add_item(db):
  name=input("Name: ")
  category=input("Category: ")
  quantity=ask_int("Quantity: ")
  price=ask_float("Price: ")
  if add_item(db,name,category,quantity,price):
    print(f"Added {name}.")
  else:
    print(f"Could not add {name}. It may already exist.")

#Check the stock of an specific item
def menu_check_stock(db):
  name=input("Item name: ")
  stock=get_stock(db,name)
  if stock is None:
    print(f"No item called {name}")
  else:
    print(f"{name}: {stock} in stock.")

#It records a new delivery, saving the name, quantity and date
def menu_record_delivery(db):
  name=input("Item name: ")
  quantity=ask_int("Quantity arrived: ")
  if record_delivery(db,name,quantity,date.today().isoformat()):
    print(f"Recorded delivery of: {quantity} {name}")
  else:
    print("Delivery failed")

#Place a new order
def menu_place_order(db):
  name=input("Item name: ")
  quantity=ask_int("Quantity ordered: ")
  if place_order(db,name,quantity,date.today().isoformat()):
    print(f"Order of {quantity} {name} placed")
  else:
    print(f"Order failed")

#It prints all the items below a defined limit
def menu_low_stock(db):
  limit=ask_int("Minimum par level: ")
  under_limit_stock=low_stock(db,limit)
  if len(under_limit_stock)==0:
    print(f"No item is below {limit}")
  else:
    for name in under_limit_stock:
      print(f"{name}")

#Prints the total inventory value
def menu_inventory_value(db):
  total_value=inventory_value(db)
  if total_value is None:
    print("Inventory value: $0.00")
  else:
    print(f"Inventory value: ${total_value:.2f}")

#Prints the items for each category
def menu_stock_by_category(db):
  stock=stock_by_category(db)
  for category,total in stock.items():
    print(f"{category:<12}{total:<12}")

#Prints the most ordered item 
def menu_most_ordered(db):
  ordered_most=most_ordered(db)
  if ordered_most is None:
    print(f"No orders yet")
  else:
    print(f"Most ordered item: {ordered_most}")

#Dictionary that maps each choice to its handler
menu={
  "1":menu_list_items,
  "2":menu_add_item,
  "3":menu_check_stock,
  "4":menu_record_delivery,
  "5":menu_place_order,
  "6":menu_low_stock,
  "7":menu_inventory_value,
  "8":menu_stock_by_category,
  "9":menu_most_ordered,
}

db=sqlite3.connect("inventory.db") 
create_tables(db)

while True:
  print ()
  print("1. List items")
  print("2. Add an item")
  print("3. Check stock")
  print("4. Record a delivery")
  print("5. Place an order")
  print("6. Low-stock report")
  print("7. Inventory value")
  print("8. Stock by category")
  print("9. Most ordered item")
  print("0. Quit")
  choice=input("Choose an option: ")

  if choice =="0":
    print("Goodbye")
    break

  if choice in menu:
    action=menu[choice]
    action(db)
  else:
    print("Please choose a number from the menu")


db.close()
  