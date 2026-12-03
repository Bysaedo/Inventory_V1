# Kitchen Inventory

A simple command-line inventory app for restaurants and bars, built with Python and SQLite.

## Features

- Add items and check their stock
- Record deliveries (adds to stock) and orders (takes from stock)
- Low-stock report for items below a par level you choose
- Total inventory value, stock by category, and the most ordered item

Data is saved in `inventory.db`, so it's still there the next time you run the app.

## How to run

Requires Python 3. No packages to install.

```bash
git clone https://github.com/Bysaedo/Inventory_V1.git
cd Inventory_V1
python main.py
```

## Project structure

- `database.py`: creates the tables and holds all the SQL queries
- `main.py`: the menu that talks to the user

## How it works

- Three tables: `items`, `orders` and `deliveries`. Orders and deliveries point to an item by its `id`.
- An order adds a row to `orders` and lowers the stock in `items` in one transaction, so both happen or neither does.
- A `CHECK (quantity >= 0)` constraint stops an order from taking more than what's in stock.
- Queries use `?` placeholders to prevent SQL injection.
- The menu is a dictionary that maps each option to its function.

## What's next

- Automated tests
- Editing and deleting items
- A web version
