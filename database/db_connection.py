import mysql.connector
from config import DB_CONFIG


def get_connection():
    """
    Establish connection to MySQL database.
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            print("Successfully connected to MySQL!")

        return connection

    except mysql.connector.Error as error:
        print(f"Database connection failed: {error}")
        return None
def insert_products(df):
    """
    Insert cleaned product data into MySQL.
    """

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """
        INSERT INTO products (
            product_name,
            price,
            availability,
            image_url,
            product_url
        )
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            product_name = VALUES(product_name),
            price = VALUES(price),
            availability = VALUES(availability),
            image_url = VALUES(image_url)
    """

    try:
        records = [
            tuple(row)
            for row in df[
                [
                    "product_name",
                    "price",
                    "availability",
                    "image_url",
                    "product_url"
                ]
            ].itertuples(index=False, name=None)
        ]

        cursor.executemany(query, records)
        connection.commit()

        print(f"Successfully processed {cursor.rowcount} product records.")

    except Exception as error:
        connection.rollback()
        print(f"Error inserting products: {error}")

    finally:
        cursor.close()
        connection.close()