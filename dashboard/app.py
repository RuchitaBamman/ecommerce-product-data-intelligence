
import streamlit as st
import pandas as pd
from pathlib import Path


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Product Intelligence Dashboard",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

.hero {
    background: linear-gradient(120deg, #172554, #31558c);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 36px;
    margin-bottom: 10px;
}

.hero p {
    color: #e0e7ff !important;
    font-size: 17px;
}

div[data-testid="stMetric"] {
    background-color: #ffffff !important;
    padding: 20px;
    border: 1px solid #e2e8f0;
    border-radius: 13px;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricLabel"],
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #172554 !important;
}

div[data-testid="stMetric"] svg {
    color: #2563eb !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff;
    border-radius: 13px;
    border-color: #e2e8f0;
}

h1, h2, h3 {
    color: #172554;
}

.product-title {
    font-size: 16px;
    font-weight: 700;
    color: #172554;
    min-height: 55px;
}

.small-caption {
    color: #64748b;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD DATA
# =====================================================

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "cleaned_products.csv"
)


@st.cache_data
def load_data():

    data = pd.read_csv(DATA_PATH)

    required_columns = [
        "product_name",
        "price",
        "availability",
        "product_url"
    ]

    missing = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

    data["product_name"] = (
        data["product_name"].fillna("").astype(str)
    )

    data["availability"] = (
        data["availability"].fillna("Unknown").astype(str)
    )

    data["price"] = pd.to_numeric(
        data["price"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["product_name", "price", "product_url"]
    )

    data = data[
        (data["product_name"].str.strip() != "") &
        (data["price"] >= 0)
    ]

    data = data.drop_duplicates(
        subset=["product_url"]
    )

    return data.reset_index(drop=True)


try:
    df = load_data()

except Exception as error:
    st.error(f"Unable to load product data: {error}")
    st.stop()


if df.empty:
    st.warning("No product records are available.")
    st.stop()


# =====================================================
# 4. CALCULATE BUSINESS METRICS
# =====================================================

total_products = len(df)

average_price = df["price"].mean()

minimum_price = df["price"].min()

maximum_price = df["price"].max()

in_stock_count = (
    df["availability"]
    .str.strip()
    .str.lower()
    .eq("in stock")
    .sum()
)

in_stock_percentage = (
    in_stock_count / total_products
) * 100


# =====================================================
# 5. HERO HEADER
# =====================================================

st.markdown("""
<div class="hero">
<h1>📚 Product Intelligence Dashboard</h1>
<p>
Explore product listings, understand pricing patterns,
discover products and answer important business questions.
</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# 6. KPI CARDS
# =====================================================

st.subheader("📊 Catalogue Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Products",
    f"{total_products:,}"
)

col2.metric(
    "Average Listed Price",
    f"£{average_price:.2f}"
)

col3.metric(
    "Lowest Listed Price",
    f"£{minimum_price:.2f}"
)

col4.metric(
    "Highest Listed Price",
    f"£{maximum_price:.2f}"
)

st.caption(
    f"{in_stock_count:,} listings marked in stock "
    f"({in_stock_percentage:.1f}% of the catalogue)."
)

st.divider()


# =====================================================
# 7. BUSINESS QUESTIONS
# =====================================================

st.subheader("💡 What Would You Like to Know?")

st.caption(
    "Select a question to discover useful insights "
    "from the product catalogue."
)


if "business_question" not in st.session_state:
    st.session_state.business_question = "none"


q1, q2, q3 = st.columns(3)
q4, q5, q6 = st.columns(3)


if q1.button("💰 Cheapest Products", width="stretch"):
    st.session_state.business_question = "cheapest"

if q2.button("📈 Highest-Priced Products", width="stretch"):
    st.session_state.business_question = "highest"

if q3.button("🎯 Above Average Price", width="stretch"):
    st.session_state.business_question = "above_average"

if q4.button("📊 Price Distribution", width="stretch"):
    st.session_state.business_question = "distribution"

if q5.button("📦 Availability Summary", width="stretch"):
    st.session_state.business_question = "availability"

if q6.button("💳 Products Within Budget", width="stretch"):
    st.session_state.business_question = "budget"


question = st.session_state.business_question


# =====================================================
# 8. DISPLAY BUSINESS ANSWERS
# =====================================================

if question != "none":

    st.divider()

    if question == "cheapest":

        st.markdown("### 💰 10 Cheapest Products")

        result = df.nsmallest(10, "price")

        st.dataframe(
            result[
                ["product_name", "price", "availability"]
            ],
            column_config={
                "product_name": "Product Name",
                "price": st.column_config.NumberColumn(
                    "Listed Price (£)",
                    format="£%.2f"
                ),
                "availability": "Availability"
            },
            width="stretch",
            hide_index=True
        )

    elif question == "highest":

        st.markdown("### 📈 10 Highest-Priced Products")

        result = df.nlargest(10, "price")

        st.dataframe(
            result[
                ["product_name", "price", "availability"]
            ],
            column_config={
                "product_name": "Product Name",
                "price": st.column_config.NumberColumn(
                    "Listed Price (£)",
                    format="£%.2f"
                ),
                "availability": "Availability"
            },
            width="stretch",
            hide_index=True
        )

    elif question == "above_average":

        st.markdown("### 🎯 Products Above Average Price")

        result = df[
            df["price"] > average_price
        ].sort_values(
            "price",
            ascending=False
        )

        a, b = st.columns(2)

        a.metric(
            "Products Above Average",
            len(result)
        )

        b.metric(
            "Average Listed Price",
            f"£{average_price:.2f}"
        )

        st.dataframe(
            result[
                ["product_name", "price", "availability"]
            ],
            width="stretch",
            hide_index=True
        )

    elif question == "distribution":

        st.markdown("### 📊 Price Distribution")

        bins = pd.cut(
            df["price"],
            bins=8,
            include_lowest=True
        )

        distribution = (
            bins.value_counts()
            .sort_index()
        )

        distribution.index = distribution.index.astype(str)

        st.bar_chart(
            distribution,
            x_label="Price Range (£)",
            y_label="Number of Products"
        )

    elif question == "availability":

        st.markdown("### 📦 Availability Summary")

        summary = (
            df["availability"]
            .value_counts()
            .reset_index()
        )

        summary.columns = [
            "Availability",
            "Product Count"
        ]

        a, b = st.columns(2)

        a.metric("Marked In Stock", in_stock_count)

        b.metric(
            "In-Stock Percentage",
            f"{in_stock_percentage:.1f}%"
        )

        st.bar_chart(
            summary.set_index("Availability")
        )

        st.dataframe(
            summary,
            width="stretch",
            hide_index=True
        )

    elif question == "budget":

        st.markdown("### 💳 Products Within Your Budget")

        budget = st.number_input(
            "Maximum budget (£)",
            min_value=0.0,
            max_value=float(maximum_price),
            value=min(25.0, float(maximum_price)),
            step=5.0,
            key="business_budget"
        )

        result = df[
            df["price"] <= budget
        ].sort_values("price")

        st.metric(
            "Products Within Budget",
            len(result)
        )

        if result.empty:
            st.info(
                "No products match this budget in the catalogue."
            )
        else:
            st.dataframe(
                result[
                    ["product_name", "price", "availability"]
                ],
                width="stretch",
                hide_index=True
            )


# =====================================================
# 9. PRODUCT SEARCH
# =====================================================

st.divider()

st.subheader("🔎 Search the Product Catalogue")

st.caption(
    "Find a particular product by name or browse available listings."
)


suggestions = (
    df["product_name"]
    .drop_duplicates()
    .head(5)
    .tolist()
)

st.write("**Try searching for:**")

st.caption(" • ".join(suggestions))


search = st.text_input(
    "Search products",
    placeholder="Enter a product name..."
)


# =====================================================
# 10. FILTERS
# =====================================================

st.sidebar.title("🎯 Refine Your Search")

st.sidebar.caption(
    "Narrow down the product catalogue."
)


price_range = st.sidebar.slider(
    "Price Range (£)",
    min_value=float(minimum_price),
    max_value=float(maximum_price),
    value=(
        float(minimum_price),
        float(maximum_price)
    )
)


availability_options = (
    ["All"] +
    sorted(df["availability"].unique().tolist())
)

selected_availability = st.sidebar.selectbox(
    "Availability",
    availability_options
)


sort_option = st.sidebar.selectbox(
    "Sort Products",
    [
        "Name: A to Z",
        "Price: Low to High",
        "Price: High to Low"
    ]
)


# =====================================================
# 11. APPLY FILTERS
# =====================================================

filtered_df = df.copy()


if search.strip():

    filtered_df = filtered_df[
        filtered_df["product_name"].str.contains(
            search.strip(),
            case=False,
            na=False,
            regex=False
        )
    ]


filtered_df = filtered_df[
    (filtered_df["price"] >= price_range[0]) &
    (filtered_df["price"] <= price_range[1])
]


if selected_availability != "All":

    filtered_df = filtered_df[
        filtered_df["availability"] == selected_availability
    ]


if sort_option == "Name: A to Z":

    filtered_df = filtered_df.sort_values("product_name")

elif sort_option == "Price: Low to High":

    filtered_df = filtered_df.sort_values("price")

elif sort_option == "Price: High to Low":

    filtered_df = filtered_df.sort_values(
        "price",
        ascending=False
    )


# =====================================================
# 12. PRODUCT CATALOGUE
# =====================================================

st.divider()

st.subheader("📚 Browse Products")

st.write(
    f"Showing {len(filtered_df):,} matching products "
    f"out of {total_products:,}."
)


if filtered_df.empty:

    st.warning("No matching products found.")

    st.info(
        "Try another product name or adjust the filters "
        "to discover more listings."
    )

else:

    display_products = filtered_df.head(30)

    if len(filtered_df) > 30:

        st.caption(
            "Showing the first 30 results. "
            "Use the search and filters to narrow your results."
        )

    product_columns = st.columns(3)

    for index, (_, product) in enumerate(
        display_products.iterrows()
    ):

        with product_columns[index % 3]:

            with st.container(border=True):

                image_url = product.get("image_url", None)

                if (
                    isinstance(image_url, str)
                    and image_url.startswith("http")
                ):

                    st.image(
                        image_url,
                        width=140
                    )

                else:

                    st.markdown("### 📖")

                st.markdown(
                    f"**{product['product_name']}**"
                )

                st.markdown(
                    f"### £{product['price']:.2f}"
                )

                st.caption(
                    f"Availability: {product['availability']}"
                )

                product_url = product["product_url"]

                if (
                    isinstance(product_url, str)
                    and product_url.startswith("http")
                ):

                    st.link_button(
                        "View Product ↗",
                        product_url,
                        width="stretch"
                    )


# =====================================================
# 13. CATALOGUE ANALYTICS
# =====================================================

st.divider()

st.subheader("📈 Catalogue Analytics")

tab1, tab2 = st.tabs([
    "Price Analysis",
    "Availability Analysis"
])


with tab1:

    left, right = st.columns(2)

    with left:

        st.write("**Price Distribution**")

        histogram = pd.cut(
            df["price"],
            bins=10,
            include_lowest=True
        ).value_counts().sort_index()

        histogram.index = histogram.index.astype(str)

        st.bar_chart(histogram)

    with right:

        st.write("**10 Highest-Priced Products**")

        st.dataframe(
            df.nlargest(
                10, "price"
            )[
                ["product_name", "price"]
            ],
            width="stretch",
            hide_index=True
        )


with tab2:

    summary = (
        df["availability"]
        .value_counts()
        .reset_index()
    )

    summary.columns = [
        "Availability",
        "Product Count"
    ]

    st.bar_chart(
        summary.set_index("Availability")
    )

    st.dataframe(
        summary,
        width="stretch",
        hide_index=True
    )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.caption(
    "Product Intelligence Dashboard | "
    "Python | Pandas | BeautifulSoup | MySQL | Streamlit"
)
