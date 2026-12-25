import pandas as pd
from database.db_connection import insert_products

# Load cleaned product data
df = pd.read_csv("data/cleaned_products.csv")

# Insert products into MySQL
insert_products(df)

print("\nProduct insertion test completed.")