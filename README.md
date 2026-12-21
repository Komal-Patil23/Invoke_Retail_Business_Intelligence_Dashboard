# Interactive Retail Business Intelligence Dashboard

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)
![Status](https://img.shields.io/badge/Status-Developed-success)

## Project Overview

The Interactive Retail Business Intelligence Dashboard is a data visualization project developed using Python, Streamlit and Plotly.

The dashboard provides an interactive way to analyze retail sales, profitability, customer behaviour, product performance and regional business performance.

It converts raw retail transaction data into meaningful visual insights through interactive charts, KPI metrics and dynamic filters.

## Objectives

- Develop an interactive business intelligence dashboard.
- Monitor sales and profit performance.
- Analyze product category and sub-category performance.
- Compare regional sales and profitability.
- Understand customer purchasing behaviour.
- Analyze shipping performance.
- Enable interactive filtering and data exploration.
- Export filtered analytical data.

## Dataset

**Dataset:** Sample Superstore Dataset

**Source:** [Kaggle – Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

The dataset contains 9,994 retail transaction records with 21 original columns, including sales, profit, customers, products, discounts, regions and shipping information.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard |
| Plotly | Interactive visualizations |

## Dashboard Features

### 1. Executive Overview

- Total sales.
- Total profit.
- Total orders.
- Unique customers.
- Overall profit margin.
- Average order value.
- Monthly sales and profit trends.

### 2. Product Analysis

- Category-wise sales.
- Category-wise profitability.
- Sub-category performance.
- Product performance comparison.

### 3. Regional Analysis

- Region-wise sales.
- Region-wise profitability.
- State-wise business performance.

### 4. Customer Insights

- Customer purchasing frequency.
- Customer sales contribution.
- Customer recency analysis.
- Customer value analysis.
- Customer segment comparison.

### 5. Shipping Analysis

- Shipping mode comparison.
- Average shipping duration.
- Sales performance by shipping mode.

### 6. Interactive Features

- Date range filters.
- Region filters.
- Product category filters.
- Customer segment filters.
- Shipping mode filters.
- Filtered transaction-level data.
- CSV export functionality.
- Optional compatible CSV upload.

## Project Structure

```text
Invoke_Retail_Business_Intelligence_Dashboard/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── Sample - Superstore.csv
│   └── superstore_analysis_ready.csv
│
└── docs/
    ├── DATA_DICTIONARY.md
    └── DEMO_VIDEO_SCRIPT.md
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Invoke_Retail_Business_Intelligence_Dashboard
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**4. Install the required libraries**

```bash
pip install -r requirements.txt
```

**5. Run the Streamlit dashboard**

```bash
streamlit run app.py
```

**6. Open the dashboard**

Navigate to:

```text
http://localhost:8501
```

## Expected Dashboard Insights

The dashboard enables users to:

- Monitor overall retail business performance.
- Identify profitable and underperforming product categories.
- Compare regional business performance.
- Understand customer purchasing patterns.
- Evaluate discount and profitability relationships.
- Examine shipping performance.
- Export filtered data for further analysis.

## Business Value

This dashboard supports business decision-making by presenting important performance indicators and interactive analytical views in a centralized interface.

It helps users explore business performance, identify opportunities and investigate potential profitability issues.

## Future Enhancements

- Sales forecasting using machine learning.
- Advanced customer segmentation.
- Automated business reports.
- Cloud deployment.
- Real-time data integration.

## Author

**Komal Patil**

Computer Science Engineering | AI & Data Science

GitHub: https://github.com/Komal-Patil23

---

*Developed as an interactive Business Intelligence and Data Visualization project using Python.*
