# Sales Data Analysis (Global Superstore)

Exploratory Data Analysis (EDA) on the Global Superstore dataset using Python, Pandas, NumPy, and Matplotlib in Jupyter Notebook.

## Project Overview
The goal of this project is to clean raw sales data and analyze overall revenue, profit, top-selling products, regional performance, and yearly growth trends.

## Data Cleaning Steps
- Fixed column formatting issues (renamed BOM-affected `Row ID` column).
- Handled 806 missing values in `Postal Code` by filling them with `0` to retain all international sales records.
- Checked for duplicate records (0 duplicates found).
- Converted `Order Date` and `Ship Date` from string to datetime format and extracted the `Year` column for trend analysis.

## Key Insights
- **Overall Performance:** Total Sales of **$1,710,971.47** and Total Profit of **$288,920.44** with an average discount of **9.28%**.
- **Top Products:** Smart phones led the sales, with **Motorola Smart Phone, Full Size** ($48,542.52) at the top, followed by Apple and Cisco smart phones.
- **Regional Performance:** **Western Europe** generated the highest sales ($259,576.28), while **Eastern Asia** ($37,911.16) and **Southern Asia** ($37,536.60) led in total profit.
- **Yearly Trend:** Sales grew consistently every year from 2012 ($293,829.82) to 2015 ($607,727.03), with profit peaking in 2015 ($104,492.36).

## Visualizations
- **Bar Chart:** Top 10 Regions by Profit
- **Line Chart:** Yearly Sales vs Profit Trend (2012 - 2015)
- **Horizontal Bar Chart:** Top 5 Products by Sales

## Tools & Libraries Used
- Python 3
- Pandas & NumPy
- Matplotlib
- Jupyter Notebook
