import pandas as pd

from processing.cleaner import clean_product_data
from processing.validator import validate_product_data

# Load raw data
df = pd.read_csv("data/products.csv")

# Clean data
cleaned_df = clean_product_data(df)

# Validate cleaned data
results = validate_product_data(cleaned_df)

print("\n========== DATA VALIDATION REPORT ==========\n")

for check, result in results.items():
    print(f"{check}: {result}")

# Save cleaned data
cleaned_df.to_csv(
    "data/cleaned_products.csv",
    index=False,
    encoding="utf-8-sig"
)