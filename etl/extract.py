from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw")


def extract_customer():
    """
    Membaca dataset customer.
    """

    file_path = RAW_PATH / "olist_customers_dataset.csv"

    customers = pd.read_csv(file_path)

    print("=" * 50)
    print("EXTRACT CUSTOMER")
    print("=" * 50)
    print(f"Jumlah data : {len(customers)}")
    print(f"Jumlah kolom: {len(customers.columns)}")
    print()

    return customers


def extract_product():
    """
    Membaca dataset product.
    """

    file_path = RAW_PATH / "olist_products_dataset.csv"

    products = pd.read_csv(file_path)

    print("=" * 50)
    print("EXTRACT PRODUCT")
    print("=" * 50)
    print(f"Jumlah data : {len(products)}")
    print(f"Jumlah kolom: {len(products.columns)}")
    print()

    return products

def extract_seller():
    """
    Membaca dataset seller.
    """

    file_path = RAW_PATH / "olist_sellers_dataset.csv"

    sellers = pd.read_csv(file_path)

    print("=" * 50)
    print("EXTRACT SELLER")
    print("=" * 50)
    print(f"Jumlah data : {len(sellers)}")
    print(f"Jumlah kolom: {len(sellers.columns)}")
    print()

    return sellers

def extract_orders():
    """
    Membaca dataset orders.
    """

    file_path = RAW_PATH / "olist_orders_dataset.csv"

    orders = pd.read_csv(file_path)

    print("=" * 50)
    print("EXTRACT ORDERS")
    print("=" * 50)
    print(f"Jumlah data : {len(orders)}")
    print(f"Jumlah kolom: {len(orders.columns)}")
    print()

    return orders

def extract_fact():
    """
    Membaca dataset yang dibutuhkan untuk fact_sales.
    """

    orders = pd.read_csv(RAW_PATH / "olist_orders_dataset.csv")

    order_items = pd.read_csv(RAW_PATH / "olist_order_items_dataset.csv")

    payments = pd.read_csv(RAW_PATH / "olist_order_payments_dataset.csv")

    print("=" * 50)
    print("EXTRACT FACT SALES")
    print("=" * 50)

    print(f"Orders      : {len(orders)}")
    print(f"Order Items : {len(order_items)}")
    print(f"Payments    : {len(payments)}")
    print()

    return orders, order_items, payments