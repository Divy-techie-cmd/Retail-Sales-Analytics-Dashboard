# 🛒 Retail Sales Analytics Dashboard

Interactive dashboard built with **Python, Pandas, Plotly and Streamlit** to analyse retail sales:
KPIs, monthly trends, product & category performance, regional heatmaps, discount impact and RFM customer segmentation.

## Features
- KPI cards: sales, profit, margin, orders, AOV, YoY growth
- Filters: date range, region, category
- Tabs: Trends · Products · Regions · Customers (RFM)
- Upload your own CSV or use the bundled synthetic dataset
- Download filtered data

## Project Structure
```
retail-sales-dashboard/
├── app.py                 # Streamlit dashboard
├── requirements.txt
├── data/retail_sales.csv  # generated sample data
└── src/
    ├── generate_data.py   # creates the dataset
    ├── data_loader.py     # load + clean
    └── metrics.py         # KPIs, trends, RFM
```

## Run Locally
```bash
git clone https://github.com/Divya-techie-cmd/retail-sales-dashboard.git
cd retail-sales-dashboard
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
python src/generate_data.py
streamlit run app.py
```

## Your Own Data
CSV must contain: `order_date, category, region, sales, profit, quantity`
(optional: `order_id, customer_id, product, city, discount, payment_method`).

## Tech Stack
Python · Pandas · NumPy · Plotly · Streamlit

## Author
**Divytosh Upadhyay** — [GitHub](https://github.com/Divya-techie-cmd)
