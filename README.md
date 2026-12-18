# E-commerce Data Analysis

A beginner-friendly portfolio project using **Python, Pandas, SQL, and Power BI**.

## Project contents
- `data/ecommerce_sales.csv` — sample synthetic e-commerce transaction data (600 rows).
- `src/analysis.py` — data loading, cleaning, KPI analysis, category/customer analysis, and charts.
- `sql/analysis_queries.sql` — SQL queries for business questions.
- `outputs/` — generated KPI tables, analysis CSVs, and charts.

## Setup
```bash
pip install -r requirements.txt
```

## Run
From the project root:
```bash
python src/analysis.py
```
The script creates report CSVs and PNG charts inside `outputs/`.

## Power BI dashboard
1. Open Power BI Desktop.
2. Select **Get data → Text/CSV**.
3. Import `data/ecommerce_sales.csv`.
4. Set `order_date` to Date and `revenue` to Decimal Number.
5. Create these measures:
```DAX
Total Revenue = SUM(ecommerce_sales[revenue])
Total Orders = DISTINCTCOUNT(ecommerce_sales[order_id])
Unique Customers = DISTINCTCOUNT(ecommerce_sales[customer_id])
Units Sold = SUM(ecommerce_sales[quantity])
Average Order Value = DIVIDE([Total Revenue], [Total Orders])
```
6. Build visuals: KPI cards, monthly revenue line chart, category revenue bar chart,
   payment method chart, and a product table. Add slicers for date, category, and city.

## Data note
The included dataset is **synthetic and created for learning/demo purposes**. Do not describe its results as findings from a real company.

## Resume bullets (after running and validating the project)
- Analyzed e-commerce transaction data using Python and Pandas to evaluate revenue,
  customer purchasing patterns, and product category performance.
- Wrote SQL queries to summarize sales KPIs, monthly revenue, top products, and
  high-value customers.
- Prepared analysis outputs and charts to support an interactive Power BI dashboard.
