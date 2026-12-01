import pandas as pd
import streamlit as st

st.title("Please Dont Leave Us")
df = pd.read_csv("Telco_customer_churn.csv")

#add in a filter
contract = st.selectbox("Contract", df["Contract"].unique())

filtered = df[df["Contract"] == contract]

#write some metrics
st.write("Customers:", len(filtered))
st.write("Churn rate:", round(filtered["Churn Value"].mean(), 3))
st.write("Me gusta penguinos")

st.dataframe(filtered)
#Lets add a barchat
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()
st.bar_chart(churn_by_internet)   #can also use plotly, its a couple more lines of code but looks really good in streamlit

#Lets add a line chart
churn_by_tenure = filtered.groupby("Tenure Months")["Churn Value"].mean()
st.line_chart(churn_by_tenure)
