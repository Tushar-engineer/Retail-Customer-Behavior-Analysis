# Retail Customer Behavior & Shopping Trends Analysis

An interactive retail analytics portfolio project exploring customer behavior, purchase patterns, product-category performance, subscription status, and age-group trends.

## 🚀 Live Interactive Dashboard

**Explore the deployed Streamlit application:**

[👉 View Live Dashboard](https://retail-customer-behavior-analysis.streamlit.app/)

## Project Overview

This project brings together Python, SQL, Power BI, and DAX to prepare and analyze retail customer data and present the results in an interactive dashboard.

The Power BI dashboard includes: - KPI cards for Total Customers,
Average Purchase Value, and Average Review Rating - Subscription Status
Distribution - Revenue by Product Category - Sales by Product Category -
Customer Sales by Age Group - Revenue by Age Group - Slicers for
Subscription Status, Gender, Product Category, and Shipping Type

## Dashboard Snapshot

Add your dashboard screenshot to `05_Dashboard_Screenshots/` and use the
following image reference:

![Dashboard
Overview](05_Dashboard_Screenshots/01_dashboard_overview.png)

## Baseline Dashboard Metrics

The following values are shown when all dashboard slicers are cleared:

  Metric                       Value
  ------------------------ ---------
  Total Customers              3,900
  Average Purchase Value     \$59.76
  Average Review Rating         3.75

The dashboard also shows a subscription split of approximately 27% Yes
and 73% No.

## Tools & Technologies

-   **Python** --- data preparation and cleaning
-   **SQL** --- retail data analysis queries
-   **Power BI** --- interactive dashboard and visualizations
-   **DAX** --- dashboard measures and calculations

## Repository Structure

``` text
Retail-Customer-Behavior-Analysis/
├── 01_Dataset/
│   └── retail_customer_behavior.csv
├── 02_Python/
│   └── data_cleaning.ipynb
├── 03_SQL/
│   └── retail_analysis.sql
├── 04_PowerBI/
│   └── Retail_Customer_Behavior_Dashboard.pbix
├── 05_Dashboard_Screenshots/
│   ├── 01_dashboard_overview.png
│   └── 02_filtered_dashboard.png
├── 06_Project_Report/
│   └── Retail_Customer_Behavior_Project_Report.docx
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Explore

1.  Review the dataset in `01_Dataset/`.
2.  Open the Python notebook in `02_Python/` to review the
    data-preparation workflow.
3.  Review the SQL queries in `03_SQL/`.
4.  Open the Power BI file in `04_PowerBI/` using Power BI Desktop.
5.  Use the dashboard slicers to explore customer and shopping segments.
6.  Refer to `06_Project_Report/` for the project summary and findings.

## Key Observations

-   Clothing is the leading product category in the displayed revenue
    and sales comparisons.
-   The dashboard shows a larger share of customers with Subscription
    Status = No.
-   The dashboard provides age-group comparisons for customer sales and
    revenue.

## Project Report

The project report is available in `06_Project_Report/`.

## Notes

-   Dashboard metrics above reflect the unfiltered baseline view.
-   Confirm the filenames and screenshot paths in this README match the
    final repository before publishing.
-   Add or update package dependencies in `requirements.txt` based on
    the Python libraries actually used in the notebook.
