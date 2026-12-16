import streamlit as st
import pandas as pd
st.title("Smart Camera")
st.write(" Objects detected and tracked with YOLO")
table = pd.read_csv("detection.csv")
st.subheader("Detection log")
st.dataframe(table)
st.subheader("How many of each object ")
counts = table.groupby("object")["id"].nunique() 
st.bar_chart(counts)
