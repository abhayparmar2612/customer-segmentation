import streamlit as st
from src.predict import predict_cluster

st.title("Customer Segmentation App")

st.write("Predict customer segment")

gender = st.selectbox("Gender", ["Male","Female"])
age = st.slider("Age",18,70)
income = st.slider("Annual Income",10,150)
score = st.slider("Spending Score",1,100)

if st.button("Predict"):

    cluster = predict_cluster(gender, age, income, score)

    st.success(f"Customer belongs to Cluster {cluster}")
