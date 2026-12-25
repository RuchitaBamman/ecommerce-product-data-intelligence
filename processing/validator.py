def validate_product_data(df):
    """
    Validate scraped and cleaned product data.
    """

    validation_results = {
        "total_records": len(df),
        "missing_product_names": df["product_name"].isna().sum(),
        "missing_prices": df["price"].isna().sum(),
        "invalid_prices": (df["price"] <= 0).sum(),
        "missing_product_urls": df["product_url"].isna().sum(),
        "duplicate_product_urls": df["product_url"].duplicated().sum()
    }

    return validation_results