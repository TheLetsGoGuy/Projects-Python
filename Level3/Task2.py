import streamlit as st
import pandas as pd
import seaborn as sns
import plotly.express as px
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Visualization Tool", layout="wide")
st.title("Interactive Data Visualization Tool")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Preview of Dataset")
    st.dataframe(df.head())

    st.sidebar.header("Visualization Settings")

    plot_type = st.sidebar.selectbox("Select Plot Type", ["Scatter Plot", "Histogram", "Box Plot", "Bar Chart", "Correlation Heatmap"])

    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    if plot_type == "Scatter Plot":
        x_col = st.sidebar.selectbox("X-axis", numeric_cols)
        y_col = st.sidebar.selectbox("Y-axis", numeric_cols)
        color_col = st.sidebar.selectbox("Color By (optional)", categorical_cols + [None])
        fig = px.scatter(df, x=x_col, y=y_col, color=color_col)
        st.plotly_chart(fig, use_container_width=True)

    elif plot_type == "Histogram":
        x_col = st.sidebar.selectbox("Select Column", numeric_cols)
        fig = px.histogram(df, x=x_col)
        st.plotly_chart(fig, use_container_width=True)

    elif plot_type == "Box Plot":
        x_col = st.sidebar.selectbox("X-axis (categorical)", categorical_cols)
        y_col = st.sidebar.selectbox("Y-axis (numerical)", numeric_cols)
        fig = px.box(df, x=x_col, y=y_col)
        st.plotly_chart(fig, use_container_width=True)

    elif plot_type == "Bar Chart":
        col = st.sidebar.selectbox("Select Categorical Column", categorical_cols)
        bar_data = df[col].value_counts().reset_index()
        fig = px.bar(bar_data, x='index', y=col, labels={'index': col, col: 'Count'})
        st.plotly_chart(fig, use_container_width=True)

    elif plot_type == "Correlation Heatmap":
        corr = df[numeric_cols].corr()
        fig = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r', aspect='auto')
        st.plotly_chart(fig, use_container_width=True)
