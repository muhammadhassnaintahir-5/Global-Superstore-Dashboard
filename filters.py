
import streamlit as st
import pandas as pd


def apply_filters(df):

    st.sidebar.header("Dashboard Filters")

    if st.sidebar.button("Reset All Filters"):
        st.rerun()

    filtered_df = df.copy()

    # Date Filter
    min_date = df["Order Date"].min().date()
    max_date = df["Order Date"].max().date()

    date_range = st.sidebar.date_input(
        "Select Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        filtered_df = filtered_df[
            (filtered_df["Order Date"].dt.date >= date_range[0]) &
            (filtered_df["Order Date"].dt.date <= date_range[1])
        ]

    # Category Filter
    categories = sorted(df["Category"].dropna().unique())

    selected_categories = st.sidebar.multiselect(
        "Select Categories",
        categories,
        default=categories
    )

    filtered_df = filtered_df[
        filtered_df["Category"].isin(selected_categories)
    ]

    # Sales Filter
    min_sales = float(df["Sales"].min())
    max_sales = float(df["Sales"].max())

    sales_range = st.sidebar.slider(
        "Sales Range",
        min_value=min_sales,
        max_value=max_sales,
        value=(min_sales, max_sales)
    )

    filtered_df = filtered_df[
        filtered_df["Sales"].between(sales_range[0], sales_range[1])
    ]

    # Region Filter
    regions = sorted(df["Region"].dropna().unique())

    selected_regions = st.sidebar.multiselect(
        "Select Regions",
        regions,
        default=regions
    )

    filtered_df = filtered_df[
        filtered_df["Region"].isin(selected_regions)
    ]

    # Search Filter
    search_text = st.sidebar.text_input(
        "Search Products or Customers"
    )

    if search_text.strip():
        text_columns = filtered_df.select_dtypes(
            include="object"
        ).columns

        search_mask = filtered_df[text_columns].apply(
            lambda col: col.str.contains(
                search_text,
                case=False,
                na=False,
                regex=False
            )
        ).any(axis=1)

        filtered_df = filtered_df[search_mask]

    return filtered_df
