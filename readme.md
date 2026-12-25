# E-Commerce 360° — Sales, Customer & Profitability Intelligence

## Project Overview

E-Commerce 360° is an end-to-end data analytics project focused on understanding sales performance, customer behaviour, product profitability, returns, payment performance and marketing campaigns for an Indian e-commerce business.

The project uses a synthetic dataset of 50,000 orders covering January 2024 to November 2026. It demonstrates a complete analytics workflow, from raw data cleaning and SQL analysis to interactive business intelligence dashboards.

## Business Objectives

- Monitor order and sales performance.
- Understand customer purchasing behaviour and RFM segments.
- Identify high-performing product categories and products.
- Analyse estimated gross profit and margins.
- Evaluate returns, refunds and payment performance.
- Compare sales channels and marketing campaign performance.

## Technology Stack

| Tool | Purpose |
|---|---|
| Python | Data cleaning and preparation |
| Pandas, NumPy | Data manipulation |
| MySQL 8.0 | Database management and SQL analysis |
| Power BI | Interactive dashboards and DAX measures |
| Tableau | Additional data visualization |
| Jupyter Notebook | Exploratory data analysis |

## Dataset Overview

The project contains seven datasets:

- Customers — 15,000 records
- Products — 1,000 records
- Orders — 50,000 records
- Order Items — 88,472 records
- Payments — 50,000 records
- Returns — 1,954 records
- Marketing Campaigns — 7 records

**Total: 206,433 records**

All data is synthetic and created for portfolio and analytical practice.

## Project Workflow

1. Data understanding and exploratory analysis.
2. Data cleaning and standardization using Python.
3. Data quality checks and exception reporting.
4. Database creation and data loading in MySQL.
5. SQL-based business analysis.
6. Data modelling and DAX calculations in Power BI.
7. Interactive dashboard development.
8. Business insights and recommendations.

## Power BI Dashboard Pages

### 1. Executive Overview
- Total orders and delivered orders
- Delivered sales and average order value
- Delivery and cancellation rates
- Monthly sales trend
- Order status distribution
- Sales channel performance

### 2. Customer Intelligence
- Top 10 customers by delivered sales
- RFM customer segmentation
- Top customers by purchase frequency

### 3. Product & Profitability Intelligence
- Category sales performance
- Gross profit by category
- Gross profit margin
- Top 10 products by gross profit
- Units sold by category

### 4. Returns & Payment Intelligence
- Return status distribution
- Returns by reason
- Payment status distribution
- Payment transactions by method
- Payment amount by method

### 5. Marketing & Campaign Intelligence
- Delivered sales by campaign
- Delivered orders by campaign
- Delivered sales by acquisition channel
- Average order value by campaign

## Key Business Findings

- Total orders: 50,000.
- Delivered orders: 24,962.
- Delivered order value: approximately ₹147.61 crore.
- Average delivered order value: ₹59,135.03.
- Electronics generated the highest category sales, approximately ₹23.39 crore.
- Electronics also generated the highest estimated gross profit, approximately ₹6.38 crore.
- Electronics gross profit margin was approximately 27.27%.
- Member Rewards had the highest attributed delivered campaign sales, approximately ₹8.60 crore.
- Paid Search generated the highest delivered sales among acquisition channels.

## Data Quality and Business Limitations

- Exact duplicate records were removed during cleaning.
- Missing values were assessed and retained where filling them would introduce unsupported assumptions.
- Invalid quantities and discount values were investigated and handled.
- Business exceptions were documented separately.
- Campaign attribution is missing for approximately 62.56% of delivered orders.
- 2026 data covers January to November only.
- Gross profit is an estimated product-level measure before returns, refunds, shipping, marketing and operating expenses.
- Recorded refund amounts include different return statuses and should not be interpreted as confirmed paid refunds.
- RFM segmentation in Power BI uses fixed thresholds; its scoring method differs from the SQL quintile-based analysis.

## Project Structure

```text
E-Commerce 360/
│
├── Data/
│   ├── Raw/
│   └── Cleaned/
│
├── Notebooks/
│   └── 01_data_understanding.ipynb
│
├── SQL/
│   ├── mysql_schema.sql
│   ├── import_product.py
│   ├── import_campaigns.py
│   ├── import_orders.py
│   ├── import_order_items.py
│   ├── import_payments.py
│   └── import_returns.py
│
├── dashboards/
│   ├── powerbi/
│   └── tableau/
│
├── reports/
│
└── README.md
```

## Business Value

This project demonstrates how data analytics can support business decisions through:

- Sales performance monitoring.
- Customer segmentation and retention analysis.
- Product profitability assessment.
- Returns and payment exception monitoring.
- Marketing campaign performance evaluation.

## Disclaimer

This is an educational portfolio project using synthetic data. The findings are analytical examples and do not represent the actual performance of a real company.

## Author

Data Analytics Portfolio Project  
Skills demonstrated: Python | SQL | Excel | Power BI | Data Cleaning | Data Modelling | Business Analysis.
