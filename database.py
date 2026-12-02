import sqlite3

def create_tables(db):
  db.executescript("""
    CREATE TABLE IF NOT EXISTS items(
      id INTEGER PRIMARY KEY,
      name TEXT NOT NULL UNIQUE,
      category TEXT,
      quantity INTEGER NOT NULL CHECK (quantity>=0),
      price REAL NOT NULL
    );
    CREATE TABLE IF NOT EXISTS orders(
      id INTEGER PRIMARY KEY,
      item_id INTEGER NOT NULL REFERENCES items(id),
      quantity INTEGER NOT NULL CHECK (quantity>0),
      order_date TEXT
    );
    CREATE TABLE IF NOT EXISTS deliveries(
      id INTEGER PRIMARY KEY,
      item_id INTEGER NOT NULL REFERENCES items(id),
      quantity INTEGER NOT NULL CHECK (quantity>0),
      delivery_date TEXT
    );
  """)

# Adds a new item into the items table
def add_item(db,name,category,quantity,price):
  try:
    db.execute("INSERT INTO items (name,category,quantity,price) VALUES (?,?,?,?)", (name,category,quantity,price))
    db.commit()
    return True
  except sqlite3.Error as error:
    db.rollback()
    print("Failure to add item:", error)
    return False

#Gets the stock of items 
def get_stock(db, name):
  row=db.execute("SELECT quantity FROM items WHERE name=?", (name,)).fetchone()
  if row is None:
    return None
  return row[0]

#Returns a all items with their name, category, quantity and price
def list_items(db):
  row=db.execute("SELECT name, category, quantity, price from items ORDER BY name").fetchall()
  return row

#It register an order into the orders table and at the same time it updates the quantity of the item in the items table
def place_order(db,name,quantity,order_date):
  row=db.execute("SELECT id FROM items WHERE name=?", (name,)).fetchone()
  if row is None:
    return False
  item_id=row[0]

  try:
    db.execute("INSERT INTO orders (item_id, quantity,order_date) VALUES (?,?,?)", (item_id, quantity,order_date))
    db.execute("UPDATE items SET quantity=quantity-? WHERE id=?", (quantity,item_id,))
    db.commit()
    return True
  except sqlite3.Error as error:
    db.rollback()
    print("Failure to update order", error)
    return False

#It register a delivery  into the deliveries table and at the same time it updates the quantity of the item in the items table
def record_delivery(db,name,quantity,delivery_date):
  row=db.execute("SELECT id FROM items WHERE name=?", (name,)).fetchone()
  if row is None:
    return False
  item_id=row[0]

  try:
    db.execute("INSERT INTO deliveries (item_id,quantity,delivery_date) VALUES (?,?,?)", (item_id,quantity,delivery_date))
    db.execute("UPDATE items SET quantity=quantity+? WHERE id=?", (quantity,item_id,))
    db.commit()
    return True
  except sqlite3.Error as error:
    db.rollback()
    print ("Failure to update delivery", error)
    return False

#It returns a list of the items that are under the defined limit
def low_stock(db,limit):
  low=[]
  for row in db.execute("SELECT name FROM items WHERE quantity<? ORDER BY quantity", (limit,),):
    low.append(row[0])
  return low

#It returns the total value of the whole inventory
def inventory_value(db):
  row=db.execute("SELECT SUM(quantity*price) FROM items").fetchone()
  return row[0]

#It returns a dictionary with the amount of items for each category 
def stock_by_category(db):
  total_quantity={}
  for category,count_items in db.execute("SELECT category, SUM(quantity) FROM items GROUP BY category"):
    total_quantity[category]=count_items
  return total_quantity

#It returns the most ordered item
def most_ordered(db):
    row=db.execute("""
    SELECT items.name
    FROM orders
    JOIN items ON orders.item_id=items.id
    GROUP BY items.name
    ORDER BY SUM(orders.quantity) DESC
    LIMIT 1
    """).fetchone()
    if row is None:
      return None
    return row[0]

