<div align="center">

# 💳 Credit Card Fraud Detection System

### 🚀 Machine Learning-Based Fraud Detection using Random Forest & Streamlit

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-blue?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical_Computing-blue?logo=numpy)
![License](https://img.shields.io/badge/License-MIT-green)

Detect fraudulent credit card transactions using Machine Learning with an interactive Streamlit dashboard.

</div>

---

# 📌 Project Overview

This project predicts whether a credit card transaction is **Fraudulent** or **Genuine** using a **Random Forest Classifier** trained on an imbalanced dataset.

The application provides:

- 🏠 Home Dashboard
- ✍️ Single Transaction Prediction
- 📂 Batch CSV Prediction
- 📊 Analytics Dashboard
- 📈 Model Evaluation Metrics

---

# 🎯 Problem Statement

Credit card fraud causes significant financial losses every year. Because fraudulent transactions are extremely rare compared to genuine ones, detecting them accurately is a challenging imbalanced classification problem.

This project develops a machine learning solution capable of identifying fraudulent transactions with high precision and recall.

---

# ✨ Features

- ✅ Random Forest Classifier
- ✅ RobustScaler for Feature Scaling
- ✅ SMOTE for Class Balancing
- ✅ Single Transaction Prediction
- ✅ Batch Prediction using CSV
- ✅ Fraud Probability Score
- ✅ Download Prediction Results
- ✅ Analytics Dashboard
- ✅ Confusion Matrix
- ✅ ROC Curve
- ✅ Precision-Recall Curve
- ✅ Feature Importance
- ✅ Classification Report

---

# 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming | Python |
| Machine Learning | Scikit-learn |
| Algorithm | Random Forest |
| Imbalanced Data | SMOTE |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Deployment | Streamlit |
| Model Saving | Joblib |

---

# 🏗️ Machine Learning Workflow

```mermaid
flowchart LR

A[Dataset]
-->B[Data Cleaning]

B
-->C[EDA]

C
-->D[RobustScaler]

D
-->E[SMOTE]

E
-->F[Random Forest Training]

F
-->G[Model Evaluation]

G
-->H[Save Model]

H
-->I[Streamlit Web App]
```

---

# 📂 Project Structure

```text
credit-card-fraud-detection/
│
├── app/
│   └── app.py
│
├── models/
│   ├── random_forest_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│
├── reports/
│   ├── metrics.json
│   ├── classification_report.csv
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   ├── precision_recall_curve.png
│   └── feature_importance.png
│
├── screenshots/
│   ├── home.png
│   ├── single_prediction.png
│   ├── batch_prediction.png
│   └── analytics.png
│
├── src/
│   └── predict.py
│
├── requirements.txt
│
└── README.md
```

---

# 📊 Dataset

| Attribute | Description |
|------------|------------|
| Time | Transaction Time |
| V1 - V28 | PCA Transformed Features |
| Amount | Transaction Amount |
| Class | Target Variable |

### Target Variable

| Value | Meaning |
|--------|----------|
| 0 | Genuine |
| 1 | Fraud |

---

# 📈 Model Evaluation

The trained model is evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix
- Precision-Recall Curve
- Feature Importance

---

# 📷 Application Screenshots

## 🏠 Home

![Home](screenshots/home.png)

---

## ✍️ Single Prediction

![Single Prediction](screenshots/single_prediction.png)

---

## 📂 Batch Prediction

![Batch Prediction](screenshots/batch_prediction.png)

---

## 📊 Analytics Dashboard

![Analytics](screenshots/analytics.png)

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/Praveen-boot/credit-card-fraud-detection.git
```

Go to project directory

```bash
cd credit-card-fraud-detection
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app/app.py
```

---

# 📊 Analytics Dashboard Includes

✔ Accuracy

✔ Precision

✔ Recall

✔ F1 Score

✔ ROC-AUC

✔ Confusion Matrix

✔ ROC Curve

✔ Precision-Recall Curve

✔ Feature Importance

✔ Classification Report

---

# 🔮 Future Improvements

- 🔹 XGBoost Model
- 🔹 Deep Learning Model
- 🔹 Explainable AI (SHAP/LIME)
- 🔹 REST API Deployment
- 🔹 Docker Support
- 🔹 Cloud Deployment (AWS/Azure/GCP)

---

# 📚 Libraries Used

- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Imbalanced-learn
- Joblib

---

# 👨‍💻 Author

**Munagala Praveen Naga Kumar**

🎓 B.Tech – Computer Science & Machine Learning

📧 Email: munapraveen0007@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/munagala-praveen-naga-kumar-95b725340/

💻 GitHub: https://github.com/Praveen-boot

---

<div align="center">

### ⭐ If you found this project helpful, consider giving it a star on GitHub!

</div>