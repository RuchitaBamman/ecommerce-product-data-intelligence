import pandas as pd


def clean_product_data(df):
    """
    Clean and standardize scraped product data.
    """

    df = df.copy()

    # Remove extra spaces
    text_columns = [
        "product_name",
        "price",
        "availability"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert price from £51.77 to 51.77
    df["price"] = pd.to_numeric(
        df["price"].str.replace("£", "", regex=False),
        errors="coerce"
    )

    # Remove records with missing essential information
    df.dropna(
        subset=["product_name", "price", "product_url"],
        inplace=True
    )

    # Remove duplicate products
    df.drop_duplicates(
        subset=["product_url"],
        inplace=True
    )

    return df