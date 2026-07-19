import streamlit as st
import pandas as pd
import os
import sys
import json

# ---------------------------------------------------
# Add Project Root to Python Path
# ---------------------------------------------------
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, PROJECT_ROOT)

from src.predict import predict_transaction

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------
st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="💳",
    layout="wide"
)

# ---------------------------------------------------
# Title
# ---------------------------------------------------
st.title("💳 Credit Card Fraud Detection System")

st.markdown("""
Welcome to the **Credit Card Fraud Detection System**.

This application uses a trained **Random Forest Machine Learning Model**
to detect whether a transaction is:

- ✅ Genuine
- 🚨 Fraudulent

Choose an option from the sidebar.
""")

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------
menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📂 Batch Prediction",
        "✍️ Single Prediction",
        "📊 Analytics",
        "ℹ️ About"
    ]
)

# ===================================================
# HOME PAGE
# ===================================================

if menu == "🏠 Home":

    st.header("Welcome")

    st.info("""
This project predicts fraudulent credit card transactions using Machine Learning.

✔ Random Forest

✔ RobustScaler

✔ SHAP Explainability

✔ Streamlit Deployment
""")

# ===================================================
# BATCH PREDICTION
# ===================================================

elif menu == "📂 Batch Prediction":

    st.header("📂 Batch Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        # -------------------------------
        # Read CSV
        # -------------------------------
        df = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data")

        st.dataframe(df.head())

        # -------------------------------
        # Required Columns
        # -------------------------------
        required_columns = ["Time"]

        required_columns += [
            f"V{i}"
            for i in range(1, 29)
        ]

        required_columns.append("Amount")

        # -------------------------------
        # Validate Columns
        # -------------------------------
        missing_columns = [
            col
            for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:

            st.error(
                f"Missing Columns : {missing_columns}"
            )

            st.stop()

        # -------------------------------
        # Predict Button
        # -------------------------------
        if st.button("🚀 Predict"):

            prediction, probability = predict_transaction(df)

            result = df.copy()

            # -------------------------------
            # Prediction Column
            # -------------------------------
            result["Prediction"] = [
                "🚨 Fraud"
                if p == 1
                else "✅ Genuine"
                for p in prediction
            ]

            # -------------------------------
            # Fraud Probability
            # -------------------------------
            result["Fraud Probability (%)"] = (
                probability[:, 1] * 100
            ).round(2)

            # -------------------------------
            # Summary
            # -------------------------------
            total_transactions = len(result)

            fraud_count = (
                result["Prediction"] == "🚨 Fraud"
            ).sum()

            genuine_count = (
                result["Prediction"] == "✅ Genuine"
            ).sum()

            average_probability = (
                result["Fraud Probability (%)"]
            ).mean()

            st.success("Prediction Completed Successfully!")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total Transactions",
                total_transactions
            )

            col2.metric(
                "🚨 Fraud",
                fraud_count
            )

            col3.metric(
                "✅ Genuine",
                genuine_count
            )

            col4.metric(
                "Average Fraud Probability",
                f"{average_probability:.2f}%"
            )

            # -------------------------------
            # Prediction Table
            # -------------------------------
            st.subheader("Prediction Results")

            st.dataframe(result)

            # -------------------------------
            # Download CSV
            # -------------------------------
            csv = result.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Prediction Results",
                data=csv,
                file_name="prediction_results.csv",
                mime="text/csv"
            )
# ===================================================
# SINGLE PREDICTION
# ===================================================

elif menu == "✍️ Single Prediction":

    st.header("✍️ Single Transaction Prediction")

    st.info(
        "Enter the transaction details below and click Predict."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        time = st.number_input("Time", value=0.0)
        v1 = st.number_input("V1", value=0.0)
        v2 = st.number_input("V2", value=0.0)
        v3 = st.number_input("V3", value=0.0)
        v4 = st.number_input("V4", value=0.0)
        v5 = st.number_input("V5", value=0.0)
        v6 = st.number_input("V6", value=0.0)
        v7 = st.number_input("V7", value=0.0)
        v8 = st.number_input("V8", value=0.0)
        v9 = st.number_input("V9", value=0.0)

    with col2:
        v10 = st.number_input("V10", value=0.0)
        v11 = st.number_input("V11", value=0.0)
        v12 = st.number_input("V12", value=0.0)
        v13 = st.number_input("V13", value=0.0)
        v14 = st.number_input("V14", value=0.0)
        v15 = st.number_input("V15", value=0.0)
        v16 = st.number_input("V16", value=0.0)
        v17 = st.number_input("V17", value=0.0)
        v18 = st.number_input("V18", value=0.0)
        v19 = st.number_input("V19", value=0.0)

    with col3:
        v20 = st.number_input("V20", value=0.0)
        v21 = st.number_input("V21", value=0.0)
        v22 = st.number_input("V22", value=0.0)
        v23 = st.number_input("V23", value=0.0)
        v24 = st.number_input("V24", value=0.0)
        v25 = st.number_input("V25", value=0.0)
        v26 = st.number_input("V26", value=0.0)
        v27 = st.number_input("V27", value=0.0)
        v28 = st.number_input("V28", value=0.0)
        amount = st.number_input("Amount", value=0.0)

    if st.button("🔍 Predict Transaction"):

        transaction = pd.DataFrame([{
            "Time": time,
            "V1": v1,
            "V2": v2,
            "V3": v3,
            "V4": v4,
            "V5": v5,
            "V6": v6,
            "V7": v7,
            "V8": v8,
            "V9": v9,
            "V10": v10,
            "V11": v11,
            "V12": v12,
            "V13": v13,
            "V14": v14,
            "V15": v15,
            "V16": v16,
            "V17": v17,
            "V18": v18,
            "V19": v19,
            "V20": v20,
            "V21": v21,
            "V22": v22,
            "V23": v23,
            "V24": v24,
            "V25": v25,
            "V26": v26,
            "V27": v27,
            "V28": v28,
            "Amount": amount
        }])

        prediction, probability = predict_transaction(transaction)

        fraud_probability = probability[0][1] * 100

        st.subheader("Prediction Result")

        if prediction[0] == 1:
            st.error("🚨 Fraudulent Transaction Detected")
        else:
            st.success("✅ Genuine Transaction")

        st.metric(
            "Fraud Probability",
            f"{fraud_probability:.2f}%"
        )
# ===================================================
# ANALYTICS DASHBOARD
# ===================================================

elif menu == "📊 Analytics":

    st.header("📊 Model Performance Dashboard")

    reports_path = os.path.join(PROJECT_ROOT, "reports")

    # -----------------------------
    # Load Metrics
    # -----------------------------
    with open(os.path.join(reports_path, "metrics.json"), "r") as f:
        metrics = json.load(f)

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Accuracy", f"{metrics['accuracy']:.4f}")
    col2.metric("Precision", f"{metrics['precision']:.4f}")
    col3.metric("Recall", f"{metrics['recall']:.4f}")
    col4.metric("F1 Score", f"{metrics['f1_score']:.4f}")
    col5.metric("ROC-AUC", f"{metrics['roc_auc']:.4f}")

    st.divider()

    st.subheader("Confusion Matrix")
    st.image(
        os.path.join(reports_path, "confusion_matrix.png"),
        use_container_width=True
    )

    st.subheader("ROC Curve")
    st.image(
        os.path.join(reports_path, "roc_curve.png"),
        use_container_width=True
    )

    st.subheader("Precision-Recall Curve")
    st.image(
        os.path.join(reports_path, "precision_recall_curve.png"),
        use_container_width=True
    )

    st.subheader("Feature Importance")
    st.image(
        os.path.join(reports_path, "feature_importance.png"),
        use_container_width=True
    )

    st.subheader("Classification Report")

    report = pd.read_csv(
        os.path.join(reports_path, "classification_report.csv")
    )

    st.dataframe(report, use_container_width=True)
        