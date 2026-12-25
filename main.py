import pandas as pd
import logging

from scraper.crawler import fetch_page
from scraper.extractor import extract_products
from processing.cleaner import clean_product_data
from processing.validator import validate_product_data
from database.db_connection import insert_products


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def main():

    logging.info("========== PRODUCT INTELLIGENCE PIPELINE STARTED ==========")

    try:
        # STEP 1: WEB SCRAPING
        all_products = []

        for page in range(1, 31):

            url = BASE_URL.format(page)

            logging.info(f"Scraping page {page}")

            html = fetch_page(url)

            if html is None:
                logging.warning(f"Skipping page {page} due to fetch failure")
                continue

            products = extract_products(html, url)

            logging.info(f"Page {page}: {len(products)} products extracted")

            all_products.extend(products)

        if not all_products:
            logging.error("No products collected. Pipeline stopped.")
            return

        raw_df = pd.DataFrame(all_products)

        raw_df.drop_duplicates(
            subset=["product_url"],
            inplace=True
        )

        logging.info(f"Total scraped products: {len(raw_df)}")

        # STEP 2: DATA CLEANING
        cleaned_df = clean_product_data(raw_df)

        logging.info(f"Cleaned products: {len(cleaned_df)}")

        # STEP 3: DATA VALIDATION
        validation_results = validate_product_data(cleaned_df)

        logging.info("========== VALIDATION REPORT ==========")

        for check, result in validation_results.items():
            logging.info(f"{check}: {result}")

        # STEP 4: SAVE CLEANED DATA
        cleaned_df.to_csv(
            "data/cleaned_products.csv",
            index=False,
            encoding="utf-8-sig"
        )

        logging.info("Cleaned data saved successfully.")

        # STEP 5: DATABASE INSERTION
        insert_products(cleaned_df)

        logging.info("========== PIPELINE COMPLETED SUCCESSFULLY ==========")

    except Exception:
        logging.exception("Unexpected pipeline failure.")


if __name__ == "__main__":
    main()