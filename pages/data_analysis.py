import streamlit as st
import pandas as pd
import plotly.express as px


st.sidebar.image(
    "https://img.icons8.com/color/96/stethoscope.png",
    width=70
)

st.sidebar.title("NovaGen")

st.sidebar.caption("Healthcare AI System")

st.sidebar.success("Status : Online")

# Load CSS
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Load Dataset
df = pd.read_csv("novagen_dataset.csv")

st.title(" Data Analysis Dashboard")
st.write("Explore the NovaGen Health Dataset through interactive visualizations.")
st.divider()

st.subheader("Target Distribution")

fig = px.pie(
    df,
    names="Target",
    title="Healthy vs Unhealthy"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Age Distribution")

fig = px.histogram(
    df,
    x="Age",
    nbins=20,
    color="Target"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("BMI Distribution")

fig = px.histogram(
    df,
    x="BMI",
    color="Target"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Blood Pressure")

fig = px.box(
    df,
    x="Target",
    y="Blood_Pressure",
    color="Target"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Cholesterol Levels")

fig = px.histogram(
    df,
    x="Cholesterol",
    color="Target"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Glucose Level")

fig = px.histogram(
    df,
    x="Glucose_Level",
    color="Target"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Stress Level")

fig = px.box(
    df,
    x="Target",
    y="Stress_Level",
    color="Target"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Smoking Analysis")

fig = px.histogram(
    df,
    x="Smoking",
    color="Target",
    barmode="group"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Alcohol Consumption")

fig = px.histogram(
    df,
    x="Alcohol",
    color="Target",
    barmode="group"
)

st.plotly_chart(fig, use_container_width=True)

import plotly.figure_factory as ff

corr = df.corr(numeric_only=True)

fig = ff.create_annotated_heatmap(
    z=corr.values,
    x=list(corr.columns),
    y=list(corr.columns),
    annotation_text=corr.round(2).values,
    colorscale="Viridis"
)

st.subheader("Correlation Heatmap")

st.plotly_chart(fig, use_container_width=True)


st.divider()

st.caption(
    "© 2026 NovaGen Health Prediction System "
)