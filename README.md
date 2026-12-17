# Small Shop Inventory System

**Group number:** G05  (change this)

| Member | Full name | Student ID |
|--------|-----------|------------|
| A | Liangkaiwei | 2606896233 |
| B | Dengzixuan | 2606896196 |
| C | Rasha Aladino Rayendra | 2006606580 |

## Description
A text-menu Python program for a small shop. The owner can add products, sell
them (with bulk discounts), restock, search by name, see low-stock alerts and
review sales history. Data is saved to `shop_data.json` between runs.

## How to run
- Python version: 3.10 or newer (tested on 3.12)
- Command: `python main.py`
- Standard library only.

## Links
- Git repository: (https://github.com/KkhevyY/G05-InventrorySystem.git)
- Demo video: (paste link here)

## Where each required element is
| Element | Where |
|---------|-------|
| if/elif/else | `logic.py`: `calculate_total`, `stock_status`; `models.py`: `Product.sell` |
| match/case | `main.py`: `main()` (menu choice) |
| list | `models.py`: `Inventory.sales`; `Inventory.low_stock_products` |
| dictionary | `models.py`: `Inventory.products` (keyed by product ID) |
| tuple | `models.py`: each sale record `(id, name, qty, total)` |
| for loop | `main.py`: `print_products`, `sales_history_ui`; `logic.py`: `find_by_name` |
| while loop | `main.py`: `main()` menu loop and `ask()` |
| functions (params + return) | `logic.py`: `validate_int`, `validate_price`, `calculate_total`, `stock_status`, `find_by_name` |
| classes | `models.py`: `Product`, `Inventory` (Inventory creates/uses Product objects) |
| input validation | `logic.py` validators (try/except) + `main.py: ask()` |
| bonus: file persistence | `Inventory.save` / `Inventory.load` (JSON) |

## AI tools used
(List any AI tool you used and what for, e.g. "Claude - help drafting the first version; all members reviewed and can explain the code".)
