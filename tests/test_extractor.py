import pandas as pd
from processing.cleaner import clean_product_data

# Load raw scraped data
df = pd.read_csv("data/products.csv")

# Clean the data
cleaned_df = clean_product_data(df)

# Save cleaned data
cleaned_df.to_csv(
    "data/cleaned_products.csv",
    index=False,
    encoding="utf-8-sig"
)

# Display results
print("Original records:", len(df))
print("Cleaned records:", len(cleaned_df))

print("\nData types:")
print(cleaned_df.dtypes)

print("\nSample cleaned prices:")
print(cleaned_df[["product_name", "price"]].head())