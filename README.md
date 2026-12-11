<<<<<<< HEAD
# inventory-sales-analytics-python
Inventory and sales analytics dashboard using Python OOP, JSON and Streamlit
=======
# StockSense - Inventory and Sales Analytics

An inventory and sales analytics app built with **Python (OOP)**,
**JSON storage** and a **Streamlit** dashboard.

## Objective
Help a small business track stock, record sales and understand
performance through revenue, low-stock alerts, top products and
month-over-month growth.

## Features
- Add products with SKU, price, quantity and reorder level
- Restock and sell with validation (no overselling, no duplicate SKU)
- Low-stock warning after a sale and a low-stock alert table
- Dashboard: total revenue, stock value, low-stock count
- Top selling products (bar chart)
- Daily revenue (line chart)
- Month-over-month revenue growth (%)

## Tech Stack
Python 3, JSON, Streamlit, collections (Counter, defaultdict)

## Project Structure
- inventory.py : Backend (Inventory class, analytics)
- storage.py : JSON load/save helper
- app.py : Streamlit dashboard
- requirements.txt : Dependencies

## How to Run

**1. Clone the repo**

```bash
git clone https://github.com/kumarvicky90855-lgtm/inventory-sales-analytics-python.git
cd inventory-sales-analytics-python
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the dashboard**

```bash
streamlit run app.py
```

## Analytics Logic
- Revenue = price x quantity per sale
- Stock value = sum(price x quantity) over all products
- Low stock = quantity <= reorder level
- Growth % = (this month - previous month) / previous month x 100

## Limitations and Future Improvements
- No edit or delete product feature yet
- No login or multi-user support
- JSON storage (move to SQLite/MySQL for larger data)
- Add date-range filters, CSV export and profit (cost price) tracking

## Screenshots
![Dashboard](screenshots/inventory_sales_danalytics)

## Author
Vicky Kumar | [GitHub](https://github.com/kumarvicky90855-lgtm) | [LinkedIn](linkedin.com/in/vicky-kumar-23348231b)
>>>>>>> 637577b (Initial commit: Inventory and Sales Analytics with Streamlit dashboard)
