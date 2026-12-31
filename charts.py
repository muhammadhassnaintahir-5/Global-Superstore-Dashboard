
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")


def render_charts(df):

    st.header("📊 Data Visualizations")

    # 1. Sales by Category
    st.subheader("1. Sales by Category")

    category_sales = df.groupby("Category")["Sales"].sum()

    fig, ax = plt.subplots(figsize=(9, 5))
    category_sales.plot(kind="bar", ax=ax)
    ax.set_title("Total Sales by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales")
    plt.xticks(rotation=0)
    st.pyplot(fig)
    plt.close(fig)

    # 2. Sales Distribution
    st.subheader("2. Sales Distribution by Category")

    fig, ax = plt.subplots(figsize=(7, 5))
    category_sales.plot(kind="pie", autopct="%1.1f%%", ax=ax)
    ax.set_ylabel("")
    ax.set_title("Sales Distribution")
    st.pyplot(fig)
    plt.close(fig)

    # 3. Sales Distribution Histogram
    st.subheader("3. Sales Distribution")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.histplot(df["Sales"], bins=40, kde=True, ax=ax)
    ax.set_title("Distribution of Sales")
    ax.set_xlabel("Sales")
    st.pyplot(fig)
    plt.close(fig)

    # 4. Monthly Sales Trend
    st.subheader("4. Monthly Sales Trend")

    monthly_sales = (
        df.dropna(subset=["Order Date"])
        .set_index("Order Date")
        .resample("ME")["Sales"]
        .sum()
    )

    fig, ax = plt.subplots(figsize=(12, 5))
    monthly_sales.plot(ax=ax)
    ax.set_title("Monthly Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    st.pyplot(fig)
    plt.close(fig)

    # 5. Sales vs Profit
    st.subheader("5. Sales vs Profit")

    sample_df = df.sample(
        min(3000, len(df)),
        random_state=42
    )

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.scatterplot(
        data=sample_df,
        x="Sales",
        y="Profit",
        hue="Category",
        alpha=0.6,
        ax=ax
    )
    ax.set_title("Sales vs Profit")
    st.pyplot(fig)
    plt.close(fig)

    # 6. Profit by Category
    st.subheader("6. Profit by Category")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(
        data=df,
        x="Category",
        y="Profit",
        ax=ax
    )
    ax.set_title("Profit Distribution by Category")
    st.pyplot(fig)
    plt.close(fig)

    # 7. Correlation Heatmap
    st.subheader("7. Correlation Heatmap")

    numeric_df = df.select_dtypes(include="number")
    correlation = numeric_df.corr()

    fig, ax = plt.subplots(figsize=(11, 7))
    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        ax=ax
    )
    ax.set_title("Correlation Between Numerical Variables")
    st.pyplot(fig)
    plt.close(fig)

    # 8. Monthly Sales Area Chart
    st.subheader("8. Monthly Sales Area Chart")

    fig, ax = plt.subplots(figsize=(12, 5))
    monthly_sales.plot(kind="area", alpha=0.5, ax=ax)
    ax.set_title("Monthly Sales Overview")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    st.pyplot(fig)
    plt.close(fig)

    # 9. Orders by Ship Mode
    st.subheader("9. Orders by Ship Mode")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.countplot(
        data=df,
        x="Ship Mode",
        ax=ax
    )
    ax.set_title("Number of Orders by Ship Mode")
    ax.set_xlabel("Ship Mode")
    ax.set_ylabel("Count")
    plt.xticks(rotation=15)
    st.pyplot(fig)
    plt.close(fig)

    # 10. Profit by Customer Segment
    st.subheader("10. Profit by Customer Segment")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.violinplot(
        data=sample_df,
        x="Segment",
        y="Profit",
        ax=ax
    )
    ax.set_title("Profit Distribution by Segment")
    st.pyplot(fig)
    plt.close(fig)
