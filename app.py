import streamlit as st


st.set_page_config(
    page_title="Health Risk Prediction System",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.title("🩺 Health Risk Prediction")
st.sidebar.success("Select a page from the sidebar.")

st.title("🩺 Health Risk Prediction System")

st.markdown("""
### Predict an individual's health status using Machine Learning.

This application uses an **XGBoost Classification Model** trained on medical and lifestyle data to classify individuals as **Healthy** or **Unhealthy**.

The application includes:

-  Dashboard
-  Data Analysis
-  Health Prediction
-  About Project
""")

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

col1, col2, col3 = st.columns(3)

with col1:
    st.info(" Dataset\n\n9,549 Health Records")

with col2:
    st.success(" Model\n\nXGBoost Classifier")

with col3:
    st.warning(" Target\n\nHealthy / Unhealthy")

st.divider()

st.subheader(" Project Objective")

st.write("""
The objective of this project is to develop a machine learning model
that predicts whether an individual is healthy or unhealthy based on
their medical history, lifestyle habits, and physiological measurements.

The prediction can assist researchers in selecting participants for
clinical studies and performing health risk analysis.
""")

st.divider()

st.success(" Use the sidebar to navigate through the application.")