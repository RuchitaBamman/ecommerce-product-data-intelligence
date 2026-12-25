
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def extract_products(html, base_url):
    """
    Extract product information from webpage HTML.
    """

    if not html:
        return []

    soup = BeautifulSoup(html, "html.parser")

    products = []

    product_cards = soup.select("article.product_pod")

    for card in product_cards:

        # Extract product name
        title_element = card.select_one("h3 a")
        name = title_element.get("title", "").strip() if title_element else None

        # Extract price
        price_element = card.select_one(".price_color")
        price = price_element.get_text(strip=True) if price_element else None

        # Extract availability
        availability_element = card.select_one(".availability")
        availability = (
            availability_element.get_text(" ", strip=True)
            if availability_element else None
        )

        # Extract image URL
        image_element = card.select_one("img")
        image_url = (
            urljoin(base_url, image_element.get("src"))
            if image_element and image_element.get("src")
            else None
        )

        # Extract product URL
        product_url = (
            urljoin(base_url, title_element.get("href"))
            if title_element and title_element.get("href")
            else None
        )

        products.append({
            "product_name": name,
            "price": price,
            "availability": availability,
            "image_url": image_url,
            "product_url": product_url
        })

    return products
