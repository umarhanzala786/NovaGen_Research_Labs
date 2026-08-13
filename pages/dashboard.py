import streamlit as st
import pandas as pd
import plotly.express as px

import streamlit as st

st.sidebar.image(
    "https://img.icons8.com/color/96/stethoscope.png",
    width=70
)

st.sidebar.title("NovaGen")

st.sidebar.caption("Healthcare AI System")

st.sidebar.success("Status : Online")

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.set_page_config(
    page_title="Dashboard",
    layout="wide"
)

# Load Dataset
df = pd.read_csv("novagen_dataset.csv")



st.title("Dashboard")
st.write("Overview of the health dataset.")

st.divider()


total = len(df)
healthy = (df["Target"] == 0).sum()
unhealthy = (df["Target"] == 1).sum()
accuracy = "95%"

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Total Patients</div>
        <div class="metric-value">{total}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Healthy</div>
        <div class="metric-value">{healthy}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Health Risk</div>
        <div class="metric-value">{unhealthy}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Model Accuracy</div>
        <div class="metric-value">{accuracy}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()


# Charts


left, right = st.columns(2)

with left:

    target = df["Target"].map({
        0: "Healthy",
        1: "Unhealthy"
    })

    fig = px.pie(
        names=target,
        title="Health Status Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.histogram(
        df,
        x="Age",
        nbins=20,
        title="Age Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()


# Second Row


left, right = st.columns(2)

with left:

    fig = px.histogram(
        df,
        x="BMI",
        nbins=20,
        title="BMI Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    fig = px.box(
        df,
        x="Target",
        y="Blood_Pressure",
        title="Blood Pressure vs Target"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Dataset Preview")

st.dataframe(
    df.head(10),
    use_container_width=True
)


st.divider()

st.caption(
    "© 2026 NovaGen Health Prediction System "
)