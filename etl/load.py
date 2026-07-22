from database import engine
def load_customer(df):

    df.to_sql(
        name="dim_customer",
        con=engine,
        if_exists="append",
        index=False
    )
    print("=" * 50)
    print("LOAD CUSTOMER")
    print("=" * 50)
    print(f"{len(df)} data berhasil dimasukkan.\n")
    
    
    from database import engine
def load_product(df):

    df.to_sql(
        name="dim_product",
        con=engine,
        if_exists="append",
        index=False
    )
    print("=" * 50)
    print("LOAD PRODUCT")
    print("=" * 50)
    print(f"{len(df)} data berhasil dimasukkan.\n")
    
    
    from database import engine
def load_seller(df):

    df.to_sql(
        name="dim_seller",
        con=engine,
        if_exists="append",
        index=False
    )

    print("=" * 50)
    print("LOAD SELLER")
    print("=" * 50)
    print(f"{len(df)} data berhasil dimasukkan.\n")
    
    from database import engine
def load_date(df):
    """
    Memuat data dimensi tanggal ke PostgreSQL.
    """

    df.to_sql(
        name="dim_date",
        con=engine,
        if_exists="append",
        index=False
    )

    print("=" * 50)
    print("LOAD DATE")
    print("=" * 50)
    print(f"{len(df)} data berhasil dimasukkan.\n")
    
    from database import engine
def load_fact(df):
    """
    Memuat data fact_sales ke PostgreSQL.
    """

    df.to_sql(
        name="fact_sales",
        con=engine,
        if_exists="append",
        index=False
    )

    print("=" * 50)
    print("LOAD FACT SALES")
    print("=" * 50)
    print(f"{len(df)} data berhasil dimasukkan.\n")