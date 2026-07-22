import pandas as pd


def transform_customer(df: pd.DataFrame) -> pd.DataFrame:
    "Membersihkan dan menyiapkan data customer sebelum dimuat ke Data Warehouse."

    customers = df.copy()
    # Hapus data duplikat
    customers = customers.drop_duplicates()
    # Hilangkan spasi di awal/akhir
    customers["customer_city"] = (
        customers["customer_city"]
        .str.strip()
        .str.title()
    )
    customers["customer_state"] = (
        customers["customer_state"]
        .str.strip()
        .str.upper()
    )
    # Pilih kolom yang dibutuhkan
    customers = customers[
        [
            "customer_id",
            "customer_unique_id",
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state",
        ]
    ]

    print("=" * 50)
    print("TRANSFORM CUSTOMER")
    print("=" * 50)
    print(f"Jumlah data setelah transform : {len(customers)}")
    print()

    return customers

def transform_product(df):
    """
    Membersihkan dan menyiapkan data product
    sebelum dimuat ke Data Warehouse.
    """

    products = df.copy()

    # Hapus data duplikat
    products = products.drop_duplicates()

    # Mengganti nama kolom agar lebih konsisten
    products = products.rename(
        columns={
            "product_name_lenght": "product_name_length",
            "product_description_lenght": "product_description_length",
        }
    )

    # Mengisi nilai kosong pada kategori
    products["product_category_name"] = (
        products["product_category_name"]
        .fillna("Unknown")
        .str.strip()
        .str.lower()
    )

    # Kolom numerik yang memiliki nilai kosong
    numeric_columns = [
        "product_name_length",
        "product_description_length",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ]

    products[numeric_columns] = (
        products[numeric_columns]
        .fillna(0)
    )

    print("=" * 50)
    print("TRANSFORM PRODUCT")
    print("=" * 50)
    print(f"Jumlah data setelah transform : {len(products)}")
    print()

    return products

def transform_seller(df):
    """
    Membersihkan dan menyiapkan data seller
    sebelum dimuat ke Data Warehouse.
    """

    sellers = df.copy()

    # Hapus data duplikat
    sellers = sellers.drop_duplicates()

    # Bersihkan nama kota
    sellers["seller_city"] = (
        sellers["seller_city"]
        .str.strip()
        .str.title()
    )

    # Standarkan kode provinsi
    sellers["seller_state"] = (
        sellers["seller_state"]
        .str.strip()
        .str.upper()
    )

    print("=" * 50)
    print("TRANSFORM SELLER")
    print("=" * 50)
    print(f"Jumlah data setelah transform : {len(sellers)}")
    print()

    return sellers


def transform_date(df):
    """
    Membuat dimensi tanggal dari order_purchase_timestamp.
    """

    dates = df.copy()

    # Ubah menjadi tipe datetime
    dates["order_purchase_timestamp"] = pd.to_datetime(
        dates["order_purchase_timestamp"]
    )

    # Ambil tanggal saja (hilangkan jam)
    dates["full_date"] = dates["order_purchase_timestamp"].dt.date

    # Hilangkan tanggal yang sama
    dates = dates[["full_date"]].drop_duplicates()

    # Ubah lagi ke datetime agar mudah diolah
    dates["full_date"] = pd.to_datetime(dates["full_date"])

    # Bangun atribut dimensi
    dates["date_key"] = dates["full_date"].dt.strftime("%Y%m%d").astype(int)
    dates["year"] = dates["full_date"].dt.year
    dates["quarter"] = dates["full_date"].dt.quarter
    dates["month"] = dates["full_date"].dt.month
    dates["month_name"] = dates["full_date"].dt.month_name()
    dates["day"] = dates["full_date"].dt.day
    dates["weekday"] = dates["full_date"].dt.weekday
    dates["weekday_name"] = dates["full_date"].dt.day_name()

    # Susun urutan kolom sesuai tabel SQL
    dates = dates[
        [
            "date_key",
            "full_date",
            "year",
            "quarter",
            "month",
            "month_name",
            "day",
            "weekday",
            "weekday_name",
        ]
    ]

    print("=" * 50)
    print("TRANSFORM DATE")
    print("=" * 50)
    print(f"Jumlah tanggal unik : {len(dates)}")
    print()

    return dates

def transform_fact(orders, order_items, payments):
    """
    Menggabungkan dataset menjadi fact_sales.
    """

    fact = pd.merge(
        orders,
        order_items,
        on="order_id",
        how="inner"
    )

    print("=" * 50)
    print("JOIN 1")
    print("=" * 50)
    print(f"Jumlah data setelah join Orders + Order Items : {len(fact)}")


    payment = (
        payments
        .groupby("order_id", as_index=False)["payment_value"]
        .sum()
    )

    fact = pd.merge(
        fact,
        payment,
        on="order_id",
        how="left"
    )

    print(f"Jumlah data setelah join Payment : {len(fact)}")

    fact["order_purchase_timestamp"] = pd.to_datetime(
        fact["order_purchase_timestamp"]
    )

    fact["date_key"] = (
        fact["order_purchase_timestamp"]
        .dt.strftime("%Y%m%d")
        .astype(int)
    )

    fact = fact[
        [
            "order_id",
            "customer_id",
            "product_id",
            "seller_id",
            "date_key",
            "price",
            "freight_value",
            "payment_value",
        ]
    ]

    print("=" * 50)
    print("TRANSFORM FACT SALES")
    print("=" * 50)
    print(f"Jumlah data akhir : {len(fact)}")
    print()

    return fact