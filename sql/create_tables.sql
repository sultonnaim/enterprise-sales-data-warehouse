CREATE TABLE dim_customer (

    customer_key SERIAL PRIMARY KEY,

    customer_id VARCHAR(50) UNIQUE,

    customer_unique_id VARCHAR(50),

    customer_city VARCHAR(100),

    customer_state VARCHAR(2)

);
CREATE TABLE dim_seller (

    seller_key SERIAL PRIMARY KEY,

    seller_id VARCHAR(50) UNIQUE,

    seller_city VARCHAR(100),

    seller_state VARCHAR(2)

);
CREATE TABLE dim_date (

    date_key INTEGER PRIMARY KEY,

    full_date DATE,

    day INTEGER,

    month INTEGER,

    year INTEGER,

    quarter INTEGER

);
CREATE TABLE fact_sales (

    sales_key SERIAL PRIMARY KEY,

    order_id VARCHAR(50),

    customer_key INTEGER,

    product_key INTEGER,

    seller_key INTEGER,

    date_key INTEGER,

    quantity INTEGER,

    price NUMERIC(10,2),

    freight_value NUMERIC(10,2),

    payment_value NUMERIC(10,2)

);

CREATE TABLE dim_product (

    product_key SERIAL PRIMARY KEY,

    product_id VARCHAR(50) UNIQUE,

    product_category_name VARCHAR(100),

    product_weight_g NUMERIC,

    product_length_cm NUMERIC,

    product_height_cm NUMERIC,

    product_width_cm NUMERIC,

    product_photos_qty INTEGER

);