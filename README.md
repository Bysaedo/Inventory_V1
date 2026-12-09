# Kitchen Inventory

A simple inventory app for restaurants and bars, built with Python, SQLite and Tkinter.

![Kitchen Inventory window](screenshot.png)

## Features

- Inventory table, with forms to add items, record deliveries (adds stock) and place orders (takes stock)
- Reports tab: low stock below a limit you choose, inventory value, stock by category, and the most ordered item
- "Simulate a busy service" button: places 20 random orders and shows what was ordered
- A terminal version (`main.py`) that uses the same database

## How to run

Requires Python 3.

```bash
git clone https://github.com/Bysaedo/Inventory_V1.git
cd Inventory_V1
python -m pip install -r requirements.txt
python gui.py
```

For the terminal version, run `python main.py`.

## Project structure

- `database.py`: creates the tables and holds all the SQL queries
- `gui.py`: the desktop window (Tkinter with a ttkbootstrap theme)
- `main.py`: the terminal menu
- `generator.py`: places random orders for the simulation
- `requirements.txt`: the one package to install

## How it works

- Three tables: `items`, `orders` and `deliveries`. Orders and deliveries point to an item by its `id`.
- An order adds a row to `orders` and lowers the stock in `items` in one transaction, so both happen or neither does.
- A `CHECK (quantity >= 0)` constraint stops an order from taking more than what's in stock.
- Queries use `?` placeholders to prevent SQL injection.
- The window and the terminal menu are two interfaces on the same data layer, `database.py`.

## What's next

- Automated tests
- Editing and deleting items
