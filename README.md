
<!-- ===================================================== -->
<!-- RETAIL SALES ANALYTICS | PREMIUM ANIMATED README -->
<!-- ===================================================== -->

<div align="center">

# 🛒 RETAIL SALES ANALYTICS DASHBOARD

### 📊 Interactive Business Intelligence & Customer Analytics

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3000&pause=1000&color=00D9FF&center=true&vCenter=true&width=850&lines=Transforming+Retail+Data+into+Insights;Sales+%7C+Profit+%7C+Customer+Analytics;Interactive+Business+Intelligence;Data+Analytics+%7C+Python+%7C+Streamlit" alt="Typing Animation"/>

<br/>

<img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>

<br/><br/>

**An interactive retail analytics platform that transforms sales transactions into actionable business insights through dynamic dashboards, customer segmentation and performance analysis.**

<br/>

</div>

---

## 🚀 Project Overview

Retail Sales Analytics Dashboard is an interactive business intelligence application developed using Python, Pandas, Plotly and Streamlit.

It enables users to explore retail business performance through sales trends, profitability analysis, product performance, regional comparisons and customer segmentation.

The dashboard supports both a bundled synthetic retail dataset and custom CSV uploads.

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 📊 Business KPIs
- Total Sales
- Total Profit
- Profit Margin
- Total Orders
- Average Order Value (AOV)
- Year-over-Year Growth

</td>
<td width="50%">

### 📈 Sales Analytics
- Monthly sales trends
- Revenue performance
- Profitability analysis
- Discount impact
- Category comparisons

</td>
</tr>
<tr>
<td width="50%">

### 🌍 Regional Analytics
- Regional sales comparison
- Geographic heatmaps
- City-level performance
- Regional profitability

</td>
<td width="50%">

### 👥 Customer Analytics
- RFM segmentation
- Customer purchasing behavior
- Recency analysis
- Frequency analysis
- Monetary value analysis

</td>
</tr>
</table>

---

## 📊 Dashboard Modules

### 1. Executive Overview

Monitor overall business performance through interactive KPI cards and sales analytics.

### 2. Sales Trends

Analyze monthly revenue patterns, sales growth and profitability over time.

### 3. Product & Category Performance

Identify high-performing products and categories using sales and profit comparisons.

### 4. Regional Analytics

Explore geographic sales distribution and regional performance through interactive visualizations.

### 5. Customer Segmentation (RFM)

Understand customer behavior using Recency, Frequency and Monetary analysis.

---

## 🏗️ Analytics Workflow

```mermaid
flowchart TD
    A["📥 Retail Sales Dataset"] --> B["🧹 Data Loading"]
    B --> C["⚙️ Data Cleaning"]
    C --> D["📊 KPI Calculation"]
    D --> E["📈 Sales Trend Analysis"]
    D --> F["🛍️ Product Analysis"]
    D --> G["🌍 Regional Analysis"]
    D --> H["👥 RFM Segmentation"]
    E --> I["🌐 Interactive Dashboard"]
    F --> I
    G --> I
    H --> I
    I --> J["📥 Filtered CSV Export"]

    style A fill:#164e63,color:#fff
    style D fill:#166534,color:#fff
    style I fill:#6b21a8,color:#fff
    style J fill:#92400e,color:#fff
```

---

## 📌 Business Metrics

| KPI | Description |
|---|---|
| Total Sales | Overall sales revenue |
| Total Profit | Total business profit |
| Profit Margin | Profit as a percentage of sales |
| Total Orders | Number of orders |
| Average Order Value | Average sales value per order |
| YoY Growth | Year-over-year sales growth |

---

## 👥 Customer Segmentation – RFM Analysis

The dashboard uses RFM analysis to understand customer purchasing behavior.

| Metric | Meaning |
|---|---|
| Recency | How recently a customer purchased |
| Frequency | How often a customer purchased |
| Monetary | How much a customer spent |

### Customer Segmentation Workflow

```mermaid
flowchart LR
    A["Customer Transactions"] --> B["Recency"]
    A --> C["Frequency"]
    A --> D["Monetary"]
    B --> E["RFM Scoring"]
    C --> E
    D --> E
    E --> F["Customer Segments"]
    F --> G["Business Insights"]

    style E fill:#166534,color:#fff
    style G fill:#6b21a8,color:#fff
```

---

## 🖥️ Dashboard Preview

<div align="center">

<img src="https://placehold.co/1000x500/0d1117/00d9ff?text=Retail+Sales+Analytics+Dashboard+Preview" width="90%" alt="Retail Sales Dashboard Preview"/>

**Interactive Retail Business Intelligence Dashboard**

</div>

Replace the placeholder with your actual Streamlit dashboard screenshot.

---

## 🎛️ Interactive Features

- Dynamic date-range filtering.
- Region-based filtering.
- Category-based filtering.
- Multiple analytics tabs.
- Custom CSV upload.
- Filtered dataset download.
- Interactive Plotly visualizations.

---

## 📂 Project Structure

```text
retail-sales-dashboard/
│
├── app.py
├── requirements.txt
│
├── data/
│   └── retail_sales.csv
│
└── src/
    ├── generate_data.py
    ├── data_loader.py
    └── metrics.py
```

---

## ⚡ Installation & Execution

### 1. Clone Repository

```bash
git clone https://github.com/Divya-techie-cmd/retail-sales-dashboard.git

cd retail-sales-dashboard
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Generate Sample Dataset

```bash
python src/generate_data.py
```

### 6. Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

## 📁 Upload Your Own Dataset

The application supports custom CSV uploads.

### Required Columns

| Column | Description |
|---|---|
| `order_date` | Transaction date |
| `category` | Product category |
| `region` | Sales region |
| `sales` | Sales amount |
| `profit` | Profit amount |
| `quantity` | Units sold |

### Optional Columns

```text
order_id
customer_id
product
city
discount
payment_method
```

---

## 🛠️ Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,pandas,numpy,git,github,vscode" alt="Technology Stack"/>

<br/><br/>

<img src="https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/Data_Analytics-Business_Intelligence-blue?style=flat-square"/>

</div>

---

## 🎯 Project Objectives

- Transform raw retail data into meaningful business insights.
- Analyze revenue and profitability trends.
- Identify high-performing products and categories.
- Evaluate regional sales performance.
- Understand customer purchasing patterns.
- Apply RFM-based customer segmentation.
- Build interactive business intelligence dashboards.
- Enable data-driven business decision-making.

---

## 👨‍💻 Author

<div align="center">

### Divytosh Upadhyay

**AI Engineer | Data Analyst | Machine Learning | Data Science**

<a href="https://github.com/Divya-techie-cmd">
<img src="https://img.shields.io/badge/GitHub-Divya--techie--cmd-181717?style=for-the-badge&logo=github"/>
</a>

<a href="https://linkedin.com/in/divytosh-upadhyay-250387290">
<img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin"/>
</a>

<br/><br/>

**Turning data into insights. Turning insights into impact.**

</div>

---

<div align="center">

### ⭐ If you find this project useful, consider giving it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00D9FF,100:7B2FF7&height=120&section=footer" width="100%"/>

</div>
