import streamlit as st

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

st.title("About NovaGen Health Prediction")

st.markdown("""
This application predicts whether a patient is **Healthy** or **Unhealthy**
based on various health parameters using a Machine Learning model.
""")

st.divider()

# Project Overview
st.header("Project Overview")

st.write("""
NovaGen Health Prediction is an AI-powered healthcare application
developed to assist in predicting a patient's health status using
medical and lifestyle information.

The system applies an XGBoost Classifier to analyze the provided
health indicators and generate predictions with confidence scores.
""")

st.divider()

# Dataset
st.header("Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", "9549")

with col2:
    st.metric("Features", "22")

with col3:
    st.metric("Target", "Healthy / Unhealthy")

st.divider()

# Model
st.header("Machine Learning Model")

st.write("""
**Model Used:** XGBoost Classifier

The model was trained using health-related features such as:

- Age
- BMI
- Blood Pressure
- Cholesterol
- Glucose Level
- Heart Rate
- Sleep Hours
- Exercise Hours
- Water Intake
- Stress Level
- Lifestyle Factors
""")

st.divider()

# Technologies
st.header("Technologies Used")

tech1, tech2 = st.columns(2)

with tech1:
    st.write("""
- Python
- Pandas
- NumPy
- Plotly
""")

with tech2:
    st.write("""
- Streamlit
- XGBoost
- Joblib
- Scikit-learn
""")

st.divider()

# Future Scope
st.header("Future Scope")

st.write("""
- Integration with hospital databases
- Real-time patient monitoring
- Cloud deployment
- Doctor dashboard
- Mobile application support
""")

st.divider()


st.caption(
    "© 2026 NovaGen Health Prediction System "
)