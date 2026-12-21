# Interactive Retail BI Dashboard – Kaggle Sample Superstore
Repository: `Invoke_Retail_Business_Intelligence_Dashboard`

Source: [Kaggle Sample Superstore Dataset – Vivek468](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Includes the uploaded 9,994-row, 21-column original CSV and a transformed analysis-ready file.

## Run locally
Python 3.10+:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local Streamlit URL (usually `http://localhost:8501`).

## Features
Date, region, category, customer-segment and ship-mode filters; KPI cards for sales, profit, orders, customers and margin; monthly trends; segment mix; discount-profit exploration; category/subcategory and regional/state analysis; customer frequency, value and recency; shipping-duration analysis; downloadable filtered data and KPI summary; optional compatible CSV upload.

## Data interpretation
The source contains no online/offline sales channel. Ship Mode is the shipping method. UnitPrice and Cost are derived in the analysis-ready CSV; details are in `docs/DATA_DICTIONARY.md`. Discount-profit relationships are descriptive, not causal.

## Submission checklist
- [x] Kaggle dataset and source link
- [x] Working Streamlit app source and dependency file
- [x] Interactive filters, KPI cards and Plotly charts
- [x] Customer, product, regional and shipping analysis
- [x] CSV exports and README
- [ ] Install dependencies and run locally
- [ ] Deploy app and add public URL (optional)
- [ ] Push to GitHub and add repository URL
- [ ] Record a 2–3 minute demo video and add link
