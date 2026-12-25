# E-commerce Product Data Extraction & Intelligence Pipeline

## Overview
A Python-based data pipeline that extracts e-commerce product listings, cleans and validates records, stores structured data in MySQL, and displays catalogue insights through a Streamlit dashboard.

## Current Implementation
- Data source: Books to Scrape
- Category: Books
- Records collected: 600
- Web scraping: Python Requests and BeautifulSoup
- Data processing: Pandas
- Database: MySQL 8.0
- Dashboard: Streamlit

## Pipeline Workflow
1. Extract product information from paginated web pages.
2. Clean and standardize data using Pandas.
3. Validate missing values, invalid prices, and duplicate URLs.
4. Store structured records in MySQL.
5. Explore products and analytics using Streamlit.

## Validation Results
- Total records: 600
- Missing product names: 0
- Missing prices: 0
- Invalid prices: 0
- Missing product URLs: 0
- Duplicate product URLs: 0

## Dashboard Features
- Product search
- Price and availability filters
- Product catalogue exploration
- Price distribution and summary analytics
- Business-oriented product queries

## Technologies
Python, Requests, BeautifulSoup, Pandas, MySQL, Streamlit, Git.

## Future Improvements
Additional marketplace integrations, cross-source product matching, historical price analysis, and advanced data engineering workflows.

## Run the Project
Install dependencies:

    pip install -r requirements.txt

Run the pipeline:

    python main.py

Launch the dashboard:

    streamlit run dashboard/app.py

## Project Scope
This prototype currently uses one practice website, Books to Scrape. Multi-marketplace integration and product matching are future enhancements.
