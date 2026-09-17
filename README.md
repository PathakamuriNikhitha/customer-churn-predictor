# Customer Churn Prediction System

A machine learning web application that predicts whether a customer is likely to churn based on customer information such as tenure, monthly charges, total charges, contract type, internet service, and payment method.

## 🚀 Live Demo

🔗 **Live Website:** https://customer-churn-predictor-kj95.onrender.com/

> Replace the above URL with the actual Render URL after deployment.

## 📌 Project Overview

Customer churn prediction helps businesses identify customers who are likely to leave their services.

This project uses **Logistic Regression** to predict customer churn and provides the prediction through a simple Flask-based web application.

The application takes customer details as input and displays:

- Churn probability
- Risk level (Low / Medium / High)
- Churn prediction

## ✨ Features

- Customer churn prediction using Machine Learning
- Logistic Regression classification
- Numerical feature preprocessing
- Categorical feature encoding using One-Hot Encoding
- Missing value handling
- Feature scaling
- Churn probability calculation
- Risk-level classification
- Flask REST API
- Simple web interface
- Deployed using Render

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS
- JavaScript
- REST API
- Render

## 🤖 Machine Learning

The model uses the following features:

### Numerical Features
- Tenure Months
- Monthly Charges
- Total Charges

### Categorical Features
- Contract
- Internet Service
- Payment Method

### Algorithm

**Logistic Regression**

The machine learning pipeline performs:

1. Missing value handling
2. Standard scaling for numerical features
3. One-Hot Encoding for categorical features
4. Logistic Regression classification

The complete preprocessing and model pipeline is saved using `joblib`.

## 📊 Model Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

## 📂 Project Structure

```text
Customer-Churn-Predictor/
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── train_model.py
├── churn_model.pkl
├── requirements.txt
└── README.md
