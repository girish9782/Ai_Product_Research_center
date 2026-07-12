import streamlit as st
import pandas as pd
from products import get_products
from ai_analysis import analyze
from sheets import save_to_sheet

st.title("AI Product Research Agent")

# Products load
products = get_products()

# Categories extract
categories = ["All Categories"]

for p in products:
    if p["category"] not in categories:
        categories.append(p["category"])

# Filters
selected_category = st.selectbox(
    "Select Category",
    categories
)

price = st.number_input(
    "Max Price",
    value=100
)

rating = st.number_input(
    "Min Rating",
    value=4.0
)

if st.button("Research Products"):

    filtered = []

    for p in products:

        category_match = (
            selected_category == "All Categories"
            or p["category"] == selected_category
        )

        if (
            category_match
            and p["price"] <= price
            and p["rating"] >= rating
        ):
            filtered.append(p)

    st.subheader("Matching Products")

    if len(filtered) == 0:
        st.warning("No products found.")

    else:

        # Results Table
        table_data = []

        for p in filtered:
            table_data.append({
                "Title": p["title"],
                "Category": p["category"],
                "Price": p["price"],
                "Rating": p["rating"]
            })

        df = pd.DataFrame(table_data)

        st.subheader("Results Table")
        st.dataframe(df)

        # CSV Download
        csv = df.to_csv(index=False)

        st.download_button(
            label="Download Results CSV",
            data=csv,
            file_name="product_research.csv",
            mime="text/csv"
        )

        st.subheader("Product Details")

        for product in filtered:

            # Product Image
            if "thumbnail" in product:
                st.image(
                    product["thumbnail"],
                    width=200
                )

            st.markdown(
                f"### {product['title']}"
            )

            st.write(
                f"**Category:** {product['category']}"
            )

            st.write(
                f"**Price:** ${product['price']}"
            )

            st.write(
                f"**Rating:** {product['rating']}"
            )

            # Brand
            if "brand" in product:
                st.write(
                    f"**Brand:** {product['brand']}"
                )

            # Description
            if "description" in product:
                st.write(
                    f"**Description:** {product['description']}"
                )

            st.divider()

        st.subheader("AI Analysis")
        save_to_sheet(filtered)

        analysis = analyze(filtered)

        st.write(analysis)