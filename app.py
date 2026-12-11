import streamlit as st
from inventory import Inventory


def show(ok, msg):
    (st.success if ok else st.error)(msg)


st.title("Inventory and Sales Analytics")
menu = st.sidebar.selectbox("Action", ["Dashboard", "Add Product", "Restock", "Sell", "All Products"])

if menu == "Add Product":
    sku = st.text_input("SKU (e.g. P101)")
    name = st.text_input("Product name")
    price = st.number_input("Price (₹)", min_value=0.0, step=1.0)
    qty = st.number_input("Opening quantity", min_value=0, step=1)
    reorder = st.number_input("Reorder level", min_value=0, value=5, step=1)
    if st.button("Add"):
        show(*Inventory.add_product(sku, name, price, int(qty), int(reorder)))

elif menu == "Restock":
    sku = st.text_input("SKU")
    qty = st.number_input("Quantity to add", min_value=1, step=1)
    if st.button("Restock"):
        show(*Inventory.restock(sku, int(qty)))

elif menu == "Sell":
    sku = st.text_input("SKU")
    qty = st.number_input("Quantity", min_value=1, step=1)
    on = st.date_input("Sale date")
    if st.button("Sell"):
        show(*Inventory.sell(sku, int(qty), str(on)))

elif menu == "All Products":
    rows = Inventory.products()
    st.table(rows) if rows else st.info("No products yet")

elif menu == "Dashboard":
    c1, c2, c3 = st.columns(3)
    c1.metric("Total revenue", f"₹{Inventory.total_revenue():,.2f}")
    c2.metric("Stock value", f"₹{Inventory.stock_value():,.2f}")
    c3.metric("Low stock items", len(Inventory.low_stock()))

    low = Inventory.low_stock()
    if low:
        st.subheader("Low stock alert")
        st.table(low)

    top = Inventory.top_products()
    if top:
        st.subheader("Top selling products")
        st.bar_chart([{"product": n, "units": q} for n, q in top], x="product", y="units")

    daily = Inventory.daily_revenue()
    if daily:
        st.subheader("Daily revenue")
        st.line_chart([{"date": d, "revenue": r} for d, r in daily.items()], x="date", y="revenue")

    growth = Inventory.monthly_growth()
    if growth:
        st.subheader("Month-over-month growth")
        st.table(growth)