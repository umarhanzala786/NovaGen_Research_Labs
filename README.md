# 🩺 NovaGen Health Risk Prediction System

NovaGen is an AI-powered healthcare application that predicts whether an individual is **Healthy** or **Unhealthy** based on medical, physiological, and lifestyle-related health parameters.

The application uses an **XGBoost Classification Model** and provides an interactive web interface built with **Streamlit**.

---

## 📌 Overview

NovaGen Health Risk Prediction System is designed to analyze health-related information and provide a predicted health status along with a confidence score.

The system includes an interactive dashboard, data analysis visualizations, health prediction interface, and project information section.

### 🎯 Objective

The objective of this project is to develop a machine learning system that can predict an individual's health status using medical history, lifestyle habits, and physiological measurements.

The system can assist in health risk analysis and support research-oriented healthcare applications.

---

## 🚀 Features

- 🏠 Interactive Home Dashboard
- 📊 Health Dataset Dashboard
- 📈 Interactive Data Analysis
- 🩺 Health Risk Prediction
- 🤖 XGBoost Classification Model
- 📋 Dataset Preview
- 📊 Interactive Plotly Visualizations
- 🎯 Prediction Confidence Score
- 💡 Health Recommendations
- 🌙 Modern Dark Healthcare UI
- 📱 Responsive Streamlit Layout

---

## 🧠 Machine Learning

### Model Used

**XGBoost Classifier**

The model was trained using health-related features including:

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
- Smoking
- Alcohol Consumption
- Diet
- Mental Health
- Physical Activity
- Medical History
- Allergies
- Diet Type
- Blood Group

The trained model is saved as:

```text
health_prediction_model.pkl
```

---

## 📊 Model Performance

The XGBoost model achieved the following results on the test dataset:

| Metric | Score |
|---|---:|
| Accuracy | 94.40% |
| Precision | 94.93% |
| Recall | 94.46% |
| F1 Score | 94.69% |

### Confusion Matrix

```text
[[849  51]
 [ 56 954]]
```

---

## 📂 Dataset

The project uses a healthcare dataset containing:

- **9,549 health records**
- **22 features**
- Binary target variable

### Target

```text
0 → Healthy
1 → Unhealthy
```

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Machine Learning

- XGBoost
- Scikit-learn

### Data Analysis

- Pandas
- NumPy

### Data Visualization

- Plotly
- Matplotlib
- Seaborn

### Web Application

- Streamlit

### Model Management

- Joblib

### Development Tools

- Jupyter Notebook
- VS Code
- Git
- GitHub

---

## 📂 Project Structure

```text
NovaGen_Research_Labs/
│
├── app.py
├── novagen_dataset.csv
├── health_prediction_model.pkl
├── NovaGen_Research_Labs.ipynb
├── requirements.txt
├── README.md
│
├── assets/
│   └── style.css
│
├── pages/
│   ├── Dashboard.py
│   ├── data_analysis.py
│   ├── health_prediction.py
│   └── about.py
│
└── utils/
    ├── __init__.py
    └── predictor.py
```

---

## 📸 Application Screenshots

### 🏠 Home Page

![Home Page](screenshots/home.png)

### 📊 Dashboard

![Dashboard](screenshots/dashboard.png)

### 📈 Data Analysis

![Data Analysis](screenshots/data_analysis.png)

### 🩺 Health Prediction

![Health Prediction](screenshots/health_prediction.png)

### ℹ️ About Project

![About Project](screenshots/about.png)

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/umarhanzala786/NovaGen_Research_Labs.git
```

### 2. Navigate to the Project Directory

```bash
cd NovaGen_Research_Labs
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

---

## 🔮 Future Enhancements

- 🏥 Integration with hospital databases
- 📡 Real-time patient monitoring
- ☁️ Cloud deployment
- 👨‍⚕️ Doctor dashboard
- 📱 Mobile application support
- 🔐 Secure patient data management
- 📊 Advanced health analytics
- 🧠 Integration with additional machine learning models

---

### Areas of Interest

- Artificial Intelligence
- Machine Learning
- Data Science
- Python
- Software Development

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

## 📜 License

This project is developed for educational and research purposes.