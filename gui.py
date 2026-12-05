import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from database import create_tables,list_items, add_item, record_delivery, place_order

def refresh_table():
  for row_id in table.get_children():
    table.delete(row_id)

  items=list_items(db)

  for name, category,quantity,price in items:
    table.insert("", tk.END, values=(name,category,quantity,f"${price:.2f}"))

  if len(items)==0:
    status_label.config(text=f"No items yet")
  else:
    status_label.config(text=f"{len(items)} items")
  
def show_selected(event):
  selected=table.selection()
  if len(selected)==0:
    return
  values=table.item(selected[0], "values")
  move_name_entry.delete(0, tk.END)
  move_name_entry.insert(0, values[0])
  status_label.config(text=f"{values[0]}: {values[2]} in stock, {values[3]} each")
  
def add_item_clicked():

  name=name_entry.get()
  category=category_entry.get()
  quantity=quantity_entry.get()
  price=price_entry.get()

  if name=="":
    messagebox.showerror("Invalid input", "Please enter an item name")
    return

  try:
    quantity=int(quantity)
  except ValueError:
    messagebox.showerror("Invalid input", "Quantity must be a whole number")
    return

  try:
    price=float(price)
  except ValueError:
    messagebox.showerror("Invalid input", "Price must be a number")
    return

  if add_item(db,name,category,quantity,price):
    refresh_table()
    name_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    messagebox.showinfo("Added", f"Added {name}")
  else:
    messagebox.showerror("Could not add", f"Could not add {name}")

def delivery_clicked():
  name=move_name_entry.get()
  quantity=move_quantity_entry.get()

  if name=="":
    messagebox.showerror("Invalid input", "Click an item in the table or type its name")
    return

  try:
    quantity=int(quantity)
  except ValueError:
    messagebox.showerror("Invalid input", "Quantity must be a whole number")
    return

  if record_delivery(db,name, quantity, date.today().isoformat()):
    refresh_table()
    move_name_entry.delete(0, tk.END)
    move_quantity_entry.delete(0, tk.END)
    messagebox.showinfo("Recorded delivery", f"Recorded delivery of {quantity} {name}")
  else:
    messagebox.showerror("Could not record the delivery", f"Could not record the delivery of {quantity} {name}")

def order_clicked():
  name=move_name_entry.get()
  quantity=move_quantity_entry.get()

  if name=="":
    messagebox.showerror("Invalid input","Click an item in the table or type its name")
    return

  try:
    quantity=int(quantity)
  except ValueError:
    messagebox.showerror("Invalid input", "Quantity must be a whole number")
    return

  if place_order(db, name, quantity, date.today().isoformat()):
    refresh_table()
    move_name_entry.delete(0, tk.END)
    move_quantity_entry.delete(0, tk.END)
    messagebox.showinfo("Placed an order", f"Placed an order of {quantity} {name}")
  else:
    messagebox.showerror("Could not place order", f"Could not place order of {quantity} {name}")


db =sqlite3.connect("inventory.db")
create_tables(db)

window=tk.Tk()
window.title("Kitchen Inventory")

columns=("name", "category","quantity","price")
table=ttk.Treeview(window, columns=columns, show="headings", height=10)

table.heading("name", text="Name")
table.column("name", width=140)

table.heading("category", text="Category")
table.column("category", width=120)

table.heading("quantity", text="Qty")
table.column("quantity", width=70, anchor="e")

table.heading("price", text="Price")
table.column("price", width=80, anchor="e")

table.grid(row=0, column=0, padx=10, pady=10)
table.bind("<<TreeviewSelect>>", show_selected)

refresh_button=ttk.Button(window, text="Refresh", command=refresh_table)
refresh_button.grid(row=1, column=0, padx=10, pady=10)

status_label=ttk.Label(window, text="")
status_label.grid(row=2, column=0, padx=10, pady=10)

add_frame=ttk.LabelFrame(window, text="Add item")
add_frame.grid(row=0, column=1, rowspan=3, padx=10, pady=10, sticky="n")

name_label=ttk.Label(add_frame, text="Name:")
name_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
name_entry=ttk.Entry(add_frame, width=18)
name_entry.grid(row=0, column=1, padx=5, pady=5)

category_label=ttk.Label(add_frame, text="Category:")
category_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
category_entry=ttk.Entry(add_frame, width=18)
category_entry.grid(row=1, column=1, padx=5, pady=5)

quantity_label=ttk.Label(add_frame, text="Quantity:")
quantity_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")
quantity_entry=ttk.Entry(add_frame, width=18)
quantity_entry.grid(row=2, column=1, padx=5, pady=5)

price_label=ttk.Label(add_frame, text="Price:")
price_label.grid(row=3, column=0, padx=5, pady=5, sticky="w")
price_entry=ttk.Entry(add_frame, width=18)
price_entry.grid(row=3, column=1, padx=5, pady=5)

add_button=ttk.Button(add_frame, text="Add item", command=add_item_clicked)
add_button.grid(row=4, column=0, padx=10, pady=10, columnspan=2)

move_frame=ttk.LabelFrame(window, text="Deliveries and orders")
move_frame.grid(row=0, column=2, rowspan=3, padx=10, pady=10, sticky="n")

move_name_label=ttk.Label(move_frame, text="Item:")
move_name_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
move_name_entry=ttk.Entry(move_frame, width=18)
move_name_entry.grid(row=0, column=1, padx=5, pady=5)

move_quantity_label=ttk.Label(move_frame, text="Quantity:")
move_quantity_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
move_quantity_entry=ttk.Entry(move_frame, width=18)
move_quantity_entry.grid(row=1, column=1, padx=5, pady=5)

delivery_button=ttk.Button(move_frame, text="Record delivery", command=delivery_clicked)
delivery_button.grid(row=2, column=0, padx=10, pady=10)

order_button=ttk.Button(move_frame, text="Place order", command=order_clicked)
order_button.grid(row=2, column=1, padx=10, pady=10)

refresh_table()
window.mainloop()

db.close()