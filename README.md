# Global Superstore Analytics Dashboard

An interactive data visualization project built with Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit. The dashboard explores the Global Superstore dataset and allows users to investigate sales, profit, orders, customers, products, and regional performance through interactive filters and visualizations.

## Project Objectives

- Load and clean a real-world dataset using Pandas.
- Perform exploratory data analysis (EDA).
- Create a range of visualizations using Matplotlib and Seaborn.
- Build an interactive dashboard with Streamlit.
- Allow users to filter the data and explore the results.

## Dataset

**Dataset name:** Global Superstore  
**Original file:** `Global Superstore.xls`  
**Dataset source URL:** https://www.kaggle.com/datasets/shekpaul/global-superstore  
**License:** The Kaggle dataset page lists the license as “Other (specified in description).” The page does not provide a clearly identified standard open-data license in the listing. Please review the dataset description and uploader's terms before redistribution or public reuse.

The dataset contains 51,290 records and 24 columns in the copy used for this project. It includes order dates, shipping information, customer and product details, sales, quantity, discount, profit, shipping cost, and region.

> Source note: This Kaggle listing matches the filename `Global Superstore.xls` and the 51,290-row, 24-column Orders table. If you originally downloaded the file from a different Kaggle upload, replace this URL with that exact page. Do not describe the dataset as public domain or freely redistributable unless its terms confirm that.

## Project Structure

```text
EDA_Project/
├── data/
│   ├── Global Superstore.xls
│   └── global_superstore_cleaned.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md
```

## Technologies Used

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Plotly (installed in the project environment, if used)

## Data Cleaning and Preparation

The data preparation work includes:
- Loading the original Excel dataset with Pandas.
- Removing leading and trailing whitespace from text fields.
- Checking for and removing duplicate records.
- Converting `Order Date` and `Ship Date` to datetime values.
- Saving the cleaned data as `global_superstore_cleaned.csv` for the dashboard.

## Exploratory Data Analysis and Visualizations

The project includes the following ten chart types:

1. **Bar chart** — compares sales across product categories.
2. **Pie chart** — shows the proportional distribution of sales by category.
3. **Histogram** — displays the distribution of sales values.
4. **Line chart** — shows monthly sales trends.
5. **Scatter plot** — explores the relationship between sales and profit.
6. **Box plot** — compares the spread of profit across categories.
7. **Heatmap** — displays correlations between numerical features.
8. **Area chart** — visualizes monthly sales over time.
9. **Count plot** — shows the frequency of shipping modes.
10. **Violin plot** — displays the distribution of profit across customer segments.

## Interactive Dashboard Features

The Streamlit dashboard includes:
- Order date range filter.
- Category multi-select filter.
- Sales range slider.
- Region multi-select filter.
- Text search across available text columns.
- Reset button to restore the filters to their default values.
- KPI cards for total sales, total profit, unique orders, and unique customers.
- A section to view the filtered dataset.

The filters are applied to the data used by the dashboard charts and KPI calculations.

## Main Findings

Use the dashboard to explore these business questions:
- Which product categories generate the highest sales?
- How do sales change over time?
- How are sales and profit related?
- How does profit vary across product categories and customer segments?
- Which shipping modes occur most frequently?
- Which numerical variables show stronger correlations?

**Add 2–3 specific findings from your own dashboard before submission.** Include actual values or comparisons visible in your charts; do not add estimates.

## Installation

1. Install Python 3.
2. Open Command Prompt or a terminal.
3. Change directory to the project folder:

   ```bash
   cd path/to/EDA_Project
   ```

4. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run the Dashboard

From the project root folder, run:

```bash
python -m streamlit run app.py
```

Streamlit will display a local URL, usually:

```text
http://localhost:8501
```

Open that address in your web browser. Keep the terminal window running while you use the dashboard. To stop the dashboard, return to the terminal and press `Ctrl + C`.

## Files Description

- `app.py` — main Streamlit application and KPI display.
- `charts.py` — functions that create and display the visualizations.
- `filters.py` — interactive dashboard filter controls.
- `requirements.txt` — Python package dependencies.
- `notebooks/analysis.ipynb` — exploratory data analysis notebook.
- `data/` — original and cleaned dataset files.

## Author

**Name:** [YOUR NAME]  
**Course:** Exploratory Data Analysis  
**Project:** Data Visualization Dashboard  
**Instructor:** Ali Hassan Sherazi  
**Submission date:** 31 December 2026
