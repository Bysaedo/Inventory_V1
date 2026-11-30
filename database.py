import sqlite3

db=sqlite3.connect(":memory:")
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

def add_item(db,name,category,quantity,price):
  try:
    db.execute("INSERT INTO items (name,category,quantity,price) VALUES (?,?,?,?)", (name,category,quantity,price))
    db.commit()
    return True
  except sqlite3.Error as error:
    db.rollback()
    print("Failure to add item:", error)
    return False

def get_stock(db, name):
  row=db.execute("SELECT quantity FROM items WHERE name=?", (name,)).fetchone()
  if row is None:
    return None
  return row[0]

def list_items(db):
  row=db.execute("SELECT name, category, quantity, price from items ORDER BY name").fetchall()
  return row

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