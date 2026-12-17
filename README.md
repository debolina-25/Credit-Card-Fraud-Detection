# 💳 Credit Card Fraud Detection Using Machine Learning

## 📌 Project Overview
Credit Card Fraud Detection is a Machine Learning project that identifies potentially fraudulent credit card transactions.

The project uses a **Random Forest Classifier** to classify transactions into two categories:
- ✅ Genuine Transaction
- 🚨 Fraudulent Transaction

It also includes a Streamlit web application where users can enter transaction details and get predictions.

## 🎯 Project Objectives
- Analyze transaction data.
- Perform data cleaning and preprocessing.
- Identify patterns in fraudulent transactions.
- Train a Machine Learning classification model.
- Predict whether a transaction is genuine or fraudulent.

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## 🤖 Machine Learning Algorithm
**Random Forest Classifier**

The model is trained using a balanced class-weight approach to help handle the imbalance between genuine and fraudulent transactions.

## ✨ Key Features
- Exploratory Data Analysis (EDA)
- Data preprocessing and scaling
- Fraud classification
- Prediction probability
- Interactive Streamlit interface
- Saved trained model for reuse

## 📂 Project Structure

```text
Credit-Card-Fraud-Detection/
│
├── Credit_Card_Fraud_Detection.ipynb
├── app.py
├── fraud_detection_model.pkl
├── fraud_scaler.pkl
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit Application

```bash
streamlit run app.py
```

## 📊 Project Workflow

1. Dataset Loading
2. Data Exploration
3. Data Cleaning
4. Feature Scaling
5. Train-Test Split
6. Random Forest Model Training
7. Model Evaluation
8. Fraud Prediction
9. Streamlit Application

## 📁 Dataset Information

This project uses a **synthetic educational dataset** containing transaction features such as Time, Amount, V1–V28, and Class.

- `0` – Genuine transaction
- `1` – Fraudulent transaction

The dataset is synthetic and does not represent real banking transactions.

## 🔮 Future Improvements
- Use real-world datasets for further evaluation.
- Integrate a database for transaction storage.
- Build real-time fraud monitoring.
- Add explainable AI using SHAP.
- Deploy the application online.

## ⚠️ Disclaimer
This project is developed for educational and learning purposes only. It is not designed or validated for real-world banking or financial fraud detection.
https://credit-card-fraud-detection-e9uueekq7qnmdovaaf4wyc.streamlit.app/
---

**Developed as a Machine Learning Project using Python.**
