import streamlit as st
import pandas as pd
from utils.predictor import predict_health


st.sidebar.image(
    "https://img.icons8.com/color/96/stethoscope.png",
    width=70
)

st.sidebar.title("NovaGen")

st.sidebar.caption("Healthcare AI System")

st.sidebar.success("Status : Online")

# CSS
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.title("Health Prediction")

st.write("Enter the patient's health information below.")

st.divider()

left, right = st.columns([2,1])

with left:

    age = st.number_input("Age",18,100,30)

    bmi = st.number_input("BMI",10.0,50.0,24.0)

    bp = st.number_input("Blood Pressure",70,220,120)

    cholesterol = st.number_input("Cholesterol",100,400,180)

    glucose = st.number_input("Glucose Level",50,300,100)

    heart_rate = st.number_input("Heart Rate",40,150,75)

    sleep = st.slider("Sleep Hours",0,12,7)

    exercise = st.slider("Exercise Hours",0,5,1)

    water = st.slider("Water Intake",1.0,6.0,2.5)

    stress = st.slider("Stress Level",1,10,5)

    smoking = st.selectbox("Smoking",[0,1])

    alcohol = st.selectbox("Alcohol",[0,1])

    diet = st.selectbox("Diet",[0,1,2])

    mental = st.selectbox("Mental Health",[0,1,2,3])

    physical = st.selectbox("Physical Activity",[0,1,2,3])

    medical = st.selectbox("Medical History",[0,1])

    allergy = st.selectbox("Allergies",[0,1])

    vegan = st.selectbox("Diet Type - Vegan",[0,1])

    vegetarian = st.selectbox("Diet Type - Vegetarian",[0,1])

    blood_ab = st.selectbox("Blood Group AB",[0,1])

    blood_b = st.selectbox("Blood Group B",[0,1])

    blood_o = st.selectbox("Blood Group O",[0,1])

    predict = st.button("Predict Health Status")

if predict:

    input_data = pd.DataFrame({

        "Age":[age],
        "BMI":[bmi],
        "Blood_Pressure":[bp],
        "Cholesterol":[cholesterol],
        "Glucose_Level":[glucose],
        "Heart_Rate":[heart_rate],
        "Sleep_Hours":[sleep],
        "Exercise_Hours":[exercise],
        "Water_Intake":[water],
        "Stress_Level":[stress],
        "Smoking":[smoking],
        "Alcohol":[alcohol],
        "Diet":[diet],
        "MentalHealth":[mental],
        "PhysicalActivity":[physical],
        "MedicalHistory":[medical],
        "Allergies":[allergy],
        "Diet_Type__Vegan":[vegan],
        "Diet_Type__Vegetarian":[vegetarian],
        "Blood_Group_AB":[blood_ab],
        "Blood_Group_B":[blood_b],
        "Blood_Group_O":[blood_o]

    })

    prediction, confidence = predict_health(input_data)

    

if predict:

    prediction, confidence = predict_health(input_data)

    confidence = float(confidence)

    st.divider()
    st.subheader("Prediction Result")

    if prediction == 0:

        st.success(" Healthy")

        st.progress(confidence / 100)

        st.metric("Confidence Score", f"{confidence:.2f}%")

        st.info("""
### Recommendation

• Continue a balanced diet

• Exercise regularly

• Maintain healthy sleep habits

• Stay hydrated

• Schedule routine health check-ups.
""")

    else:

        st.error(" Unhealthy")

        st.progress(confidence / 100)

        st.metric("Confidence Score", f"{confidence:.2f}%")

        st.warning("""
### Recommendation

• Consult a healthcare professional.

• Improve dietary habits.

• Increase physical activity.

• Monitor blood pressure and glucose.

• Reduce stress and avoid smoking/alcohol.
""")

st.divider()

st.caption(
    "© 2026 NovaGen Health Prediction System "
)