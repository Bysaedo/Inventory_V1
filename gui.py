import sqlite3
import tkinter as tk
import ttkbootstrap as ttk
from tkinter import messagebox
from datetime import date
from generator import generate_orders
from database import create_tables,list_items, add_item, record_delivery, place_order, low_stock, inventory_value, stock_by_category, most_ordered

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

def simulate_clicked():
    placed,failed,ordered =generate_orders(db,20)
    ordered_list=[]
    for name, total in ordered.items():
      ordered_list.append(f"{name}: {total}")

    message=f"Simulated 20 orders: {placed} placed, {failed} failed (not enough stock)."
    if len(ordered_list)==0:
      message=message+"\n\nNothing could be ordered."
    else:
      message=message+"\n\nOrdered:\n"+"\n".join(ordered_list)
    refresh_table()
    messagebox.showinfo("Service simulated",message)


def refresh_reports():
  try:
    limit=int(limit_entry.get())
  except ValueError:
    messagebox.showerror("Invalid input","Limit must be a whole number")
    return

  names=low_stock(db,limit)
  if len(names)==0:
    low_label.config(text=f"Nothing is below {limit}")
  else:
    low_label.config(text=f"Below {limit}: "+", ".join(names))

  value=inventory_value(db)
  if value is None:
    value=0
  value_label.config(text=f"Inventory value: ${value:.2f}")

  top=most_ordered(db)
  if top is None:
    top_label.config(text=f"Most ordered: no orders yet")
  else:
    top_label.config(text=f"Most ordered: {top}")

  categories=stock_by_category(db)
  for row_id in category_table.get_children():
    category_table.delete(row_id)
  for category,total in categories.items():
    category_table.insert("",tk.END, values=(category,total))

def tab_changed(event):
  refresh_reports()

db =sqlite3.connect("inventory.db")
create_tables(db)

window=ttk.Window(themename="superhero")
window.title("Kitchen Inventory")

notebook=ttk.Notebook(window)
notebook.grid(row=0, column=0, padx=10, pady=10)
inventory_tab=ttk.Frame(notebook)
notebook.add(inventory_tab, text="Inventory")
reports_tab=ttk.Frame(notebook)
notebook.add(reports_tab, text="Reports")
notebook.bind("<<NotebookTabChanged>>", tab_changed)

columns=("name", "category","quantity","price")
table=ttk.Treeview(inventory_tab, columns=columns, show="headings", height=10)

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

refresh_button=ttk.Button(inventory_tab, text="Refresh", command=refresh_table, bootstyle="secondary")
refresh_button.grid(row=1, column=0, padx=10, pady=10)

status_label=ttk.Label(inventory_tab, text="")
status_label.grid(row=2, column=0, padx=10, pady=10)

side_frame=ttk.Frame(inventory_tab)
side_frame.grid(row=0, column=1, rowspan=4, padx=10,pady=10, sticky="n")

add_frame=ttk.LabelFrame(side_frame, text="Add item")
add_frame.grid(row=0, column=0, padx=0, pady=(0,10), sticky="ew")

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

add_button=ttk.Button(add_frame, text="Add item", command=add_item_clicked, bootstyle="success")
add_button.grid(row=4, column=0, padx=10, pady=10, columnspan=2)

move_frame=ttk.LabelFrame(side_frame, text="Deliveries and orders")
move_frame.grid(row=1, column=0, padx=0, pady=0, sticky="ew")

move_name_label=ttk.Label(move_frame, text="Item:")
move_name_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
move_name_entry=ttk.Entry(move_frame, width=18)
move_name_entry.grid(row=0, column=1, padx=5, pady=5)

move_quantity_label=ttk.Label(move_frame, text="Quantity:")
move_quantity_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
move_quantity_entry=ttk.Entry(move_frame, width=18)
move_quantity_entry.grid(row=1, column=1, padx=5, pady=5)

delivery_button=ttk.Button(move_frame, text="Record delivery", command=delivery_clicked, bootstyle="info")
delivery_button.grid(row=2, column=0, padx=10, pady=10)

order_button=ttk.Button(move_frame, text="Place order", command=order_clicked, bootstyle="warning")
order_button.grid(row=2, column=1, padx=10, pady=10)

limit_label=ttk.Label(reports_tab, text="Low stock below:")
limit_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
limit_entry=ttk.Entry(reports_tab, width=18)
limit_entry.grid(row=0, column=1, padx=5, pady=10, sticky="w")
limit_entry.insert(0,"10")

update_button=ttk.Button(reports_tab, text="Update reports", command=refresh_reports, bootstyle="success")
update_button.grid(row=0, column=2, padx=10, pady=10)

low_label=ttk.Label(reports_tab, text="")
low_label.grid(row=1, column=0, padx=10, pady=10, columnspan=3, sticky="w")
value_label=ttk.Label(reports_tab, text="")
value_label.grid(row=2, column=0, padx=10, pady=10, columnspan=3, sticky="w")
top_label=ttk.Label(reports_tab, text="")
top_label.grid(row=3, column=0, padx=10, pady=10, columnspan=3, sticky="w")

columns=("category", "total")
category_table=ttk.Treeview(reports_tab, columns=columns, show="headings", height=6, )

category_table.heading("category", text="Category")
category_table.column("category", width=120)

category_table.heading("total", text="Total")
category_table.column("total", width=80, anchor="e")

category_table.grid(row=4, column=0, columnspan=4)

simulate_button=ttk.Button(inventory_tab, text="Simulate a busy service", command=simulate_clicked, bootstyle="danger")
simulate_button.grid(row=3, column=0, padx=10, pady=10)

refresh_table()
window.mainloop()

db.close()