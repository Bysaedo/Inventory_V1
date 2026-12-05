import sqlite3
import tkinter as tk
from tkinter import ttk
from database import create_tables,list_items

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
  status_label.config(text=f"{values[0]}: {values[2]} in stock, {values[3]} each")
  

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

refresh_table()
window.mainloop()

db.close()