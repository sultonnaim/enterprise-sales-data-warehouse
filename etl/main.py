from extract import extract_fact
from transform import transform_fact
from load import load_fact


def main():

    orders, order_items, payments = extract_fact()

    fact = transform_fact(
        orders,
        order_items,
        payments
    )

    print("=" * 50)
    print("VALIDASI FACT SALES")
    print("=" * 50)
    print(fact.isnull().sum())

    load_fact(fact)


if __name__ == "__main__":
    main()