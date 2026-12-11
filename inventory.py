# import 
from collections import Counter, defaultdict
from datetime import date

import storage


class Inventory:
    database = "inventory.json"

# load and save
    @classmethod
    def _load(cls):
        return storage.load(cls.database, {"products": [], "sales": []})

    @classmethod
    def _save(cls, db):
        storage.save(cls.database, db)

    @staticmethod
    def _find(db, sku):
        return next((p for p in db["products"] if p["sku"] == sku), None)

    @classmethod
    def add_product(cls, sku, name, price, qty, reorder_level=5):
        sku = sku.strip().upper()
        if not sku or not name.strip():
            return False, "SKU and name are required"
        if price <= 0 or qty < 0:
            return False, "Price must be > 0 and quantity cannot be negative"
        db = cls._load()
        if cls._find(db, sku):
            return False, "SKU already exists"
        db["products"].append({"sku": sku, "name": name.strip(), "price": price,
                               "qty": qty, "reorder_level": reorder_level})
        cls._save(db)
        return True, f"Product {sku} added"

    @classmethod
    def restock(cls, sku, qty):
        db = cls._load()
        product = cls._find(db, sku.strip().upper())
        if not product:
            return False, "Product not found"
        if qty <= 0:
            return False, "Quantity must be > 0"
        product["qty"] += qty
        cls._save(db)
        return True, f"{product['name']} stock is now {product['qty']}"

    @classmethod
    def sell(cls, sku, qty, on=None):
        db = cls._load()
        product = cls._find(db, sku.strip().upper())
        if not product:
            return False, "Product not found"
        if qty <= 0:
            return False, "Quantity must be > 0"
        if product["qty"] < qty:
            return False, f"Only {product['qty']} in stock"
        product["qty"] -= qty
        db["sales"].append({"sku": product["sku"], "name": product["name"], "qty": qty,
                            "revenue": round(product["price"] * qty, 2),
                            "date": on or str(date.today())})
        cls._save(db)
        msg = f"Sold {qty} x {product['name']}"
        if product["qty"] <= product["reorder_level"]:
            msg += " (Low stock, restock soon!)"
        return True, msg

    @classmethod
    def products(cls):
        return cls._load()["products"]

    @classmethod
    def low_stock(cls):
        return [p for p in cls.products() if p["qty"] <= p["reorder_level"]]

    @classmethod
    def stock_value(cls):
        return round(sum(p["price"] * p["qty"] for p in cls.products()), 2)

    @classmethod
    def total_revenue(cls):
        return round(sum(s["revenue"] for s in cls._load()["sales"]), 2)

    @classmethod
    def top_products(cls, n=3):
        counter = Counter()
        for s in cls._load()["sales"]:
            counter[s["name"]] += s["qty"]
        return counter.most_common(n)

    @classmethod
    def daily_revenue(cls):
        totals = defaultdict(float)
        for s in cls._load()["sales"]:
            totals[s["date"]] += s["revenue"]
        return dict(sorted(totals.items()))

    @classmethod
    def monthly_growth(cls):
        totals = defaultdict(float)
        for s in cls._load()["sales"]:
            totals[s["date"][:7]] += s["revenue"]
        result, prev = [], None
        for month, revenue in sorted(totals.items()):
            growth = None if prev in (None, 0) else round((revenue - prev) / prev * 100, 2)
            result.append({"month": month, "revenue": round(revenue, 2), "growth_%": growth})
            prev = revenue
        return result