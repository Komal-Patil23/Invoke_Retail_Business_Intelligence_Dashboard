from pathlib import Path
from io import BytesIO
import pandas as pd,numpy as np,streamlit as st,plotly.express as px
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title="Superstore BI",page_icon="📊",layout="wide")
st.title("Sample Superstore | Business Intelligence Dashboard")
st.caption("Kaggle retail transactions • sales • profit • customer • product • geography • shipping")
@st.cache_data
def load(upload):
    df=pd.read_csv(BytesIO(upload) if upload else ROOT/"data"/"superstore_analysis_ready.csv",parse_dates=["OrderDate","ShipDate"])
    df=df.drop_duplicates()
    df=df.dropna(subset=["OrderDate","Sales","Profit","Quantity","CustomerID"])
    df=df[df.Quantity>0].copy()
    df["Month"]=df.OrderDate.dt.to_period("M").astype(str)
    df["ShipDays"]=(df.ShipDate-df.OrderDate).dt.days
    return df
with st.sidebar:
    st.header("Filters")
    up=st.file_uploader("Upload compatible Superstore CSV (optional)",type="csv")
    df=load(up.getvalue() if up else None)
    dates=st.date_input("Order date range",(df.OrderDate.min().date(),df.OrderDate.max().date()))
    regions=st.multiselect("Region",sorted(df.Region.dropna().unique()),default=sorted(df.Region.dropna().unique()))
    cats=st.multiselect("Category",sorted(df.Category.dropna().unique()),default=sorted(df.Category.dropna().unique()))
    segs=st.multiselect("Customer segment",sorted(df.Segment.dropna().unique()),default=sorted(df.Segment.dropna().unique()))
    ships=st.multiselect("Ship mode",sorted(df.ShipMode.dropna().unique()),default=sorted(df.ShipMode.dropna().unique()))
if len(dates)==2: start,end=dates
else: start,end=df.OrderDate.min().date(),df.OrderDate.max().date()
f=df[(df.OrderDate.dt.date>=start)&(df.OrderDate.dt.date<=end)&df.Region.isin(regions)&df.Category.isin(cats)&df.Segment.isin(segs)&df.ShipMode.isin(ships)]
if f.empty: st.warning("No records match filters."); st.stop()
order=f.groupby("OrderID").agg(Sales=("Sales","sum"),Profit=("Profit","sum")).reset_index()
sales=f.Sales.sum(); profit=f.Profit.sum()
k=st.columns(5)
for c,l,v in zip(k,["Sales","Profit","Orders","Customers","Profit margin"],[f"${sales:,.0f}",f"${profit:,.0f}",f"{f.OrderID.nunique():,}",f"{f.CustomerID.nunique():,}",f"{profit/sales*100:.1f}%"]): c.metric(l,v)
st.caption(f"Average order value: ${order.Sales.mean():,.2f} | Units: {f.Quantity.sum():,} | Average discount: {f.Discount.mean()*100:.1f}%")
t1,t2,t3,t4=st.tabs(["Executive overview","Products & geography","Customer insights","Shipping & data"])
with t1:
    monthly=f.groupby("Month",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum"))
    a,b=st.columns(2); a.plotly_chart(px.line(monthly,x="Month",y="Sales",markers=True,title="Monthly sales"),use_container_width=True)
    b.plotly_chart(px.bar(monthly,x="Month",y="Profit",title="Monthly profit"),use_container_width=True)
    a,b=st.columns(2)
    a.plotly_chart(px.pie(f,names="Segment",values="Sales",title="Sales by customer segment"),use_container_width=True)
    b.plotly_chart(px.scatter(f.sample(min(2500,len(f)),random_state=4),x="Discount",y="Profit",color="Category",hover_data=["SubCategory"],title="Discount vs profit (association)"),use_container_width=True)
with t2:
    cat=f.groupby(["Category","SubCategory"],as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum"),Units=("Quantity","sum"))
    reg=f.groupby("Region",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum"))
    a,b=st.columns(2); a.plotly_chart(px.bar(cat.groupby("Category",as_index=False).sum(numeric_only=True),x="Category",y="Sales",color="Profit",title="Category sales and profit"),use_container_width=True)
    b.plotly_chart(px.bar(reg,x="Region",y="Profit",color="Sales",title="Regional profit"),use_container_width=True)
    st.subheader("Sub-category performance"); st.dataframe(cat.sort_values("Profit",ascending=False),use_container_width=True,hide_index=True)
    st.subheader("State performance"); st.dataframe(f.groupby("State",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum")).sort_values("Profit",ascending=False),use_container_width=True,hide_index=True)
with t3:
    cust=f.groupby(["CustomerID","CustomerName"],as_index=False).agg(Orders=("OrderID","nunique"),Sales=("Sales","sum"),LastOrder=("OrderDate","max"))
    cust["RecencyDays"]=(f.OrderDate.max()-cust.LastOrder).dt.days
    a,b=st.columns(2); a.plotly_chart(px.histogram(cust,x="Orders",title="Customer order frequency"),use_container_width=True)
    b.plotly_chart(px.scatter(cust,x="Orders",y="Sales",color="RecencyDays",hover_data=["CustomerName"],title="Customer value and recency"),use_container_width=True)
    st.dataframe(cust.sort_values("Sales",ascending=False).head(25),use_container_width=True,hide_index=True)
with t4:
    ship=f.groupby("ShipMode",as_index=False).agg(Orders=("OrderID","nunique"),AverageShipDays=("ShipDays","mean"),Sales=("Sales","sum"))
    st.plotly_chart(px.bar(ship,x="ShipMode",y="AverageShipDays",color="Sales",title="Average shipping days by ship mode"),use_container_width=True)
    st.dataframe(ship,use_container_width=True,hide_index=True)
    st.download_button("Download filtered transactions",f.to_csv(index=False).encode(), "filtered_superstore.csv","text/csv")
    st.download_button("Download KPI summary",pd.DataFrame([{"Sales":sales,"Profit":profit,"Orders":f.OrderID.nunique(),"Customers":f.CustomerID.nunique(),"ProfitMarginPct":profit/sales*100}]).to_csv(index=False).encode(),"superstore_kpis.csv","text/csv")
st.subheader("Automatically generated observations")
top= f.groupby("Category").Profit.sum().sort_values(ascending=False)
regp=f.groupby("Region").Profit.sum().sort_values(ascending=False)
st.write(f"- Most profitable category in current selection: **{top.index[0]}** (${top.iloc[0]:,.2f}).")
st.write(f"- Most profitable region in current selection: **{regp.index[0]}** (${regp.iloc[0]:,.2f}).")
st.caption("Source: Kaggle Sample Superstore Dataset. Ship Mode is a logistics attribute, not a sales channel. Discount associations are not causal proof.")
