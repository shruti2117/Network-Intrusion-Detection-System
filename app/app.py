
import streamlit as st
import joblib
import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="NIDS | Network Intrusion Detection",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------------------------
# 2. PROJECT PATH
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_DIR / "models"

# --------------------------------------------------
# 3. LOAD TRAINED MODELS
# --------------------------------------------------

@st.cache_resource
def load_models():

    return {
        "Decision Tree": joblib.load(
            MODEL_DIR / "controlled_decision_tree.joblib"
        ),
        "Random Forest": joblib.load(
            MODEL_DIR / "controlled_random_forest.joblib"
        ),
        "Extra Trees": joblib.load(
            MODEL_DIR / "controlled_extra_trees.joblib"
        )
    }


try:
    models = load_models()

except Exception as error:
    st.error(f"Unable to load trained models: {error}")
    st.stop()


# --------------------------------------------------
# 4. DASHBOARD HEADER
# --------------------------------------------------

st.title("🛡️ Network Intrusion Detection System")

st.subheader(
    "Machine Learning Based Network Traffic Classification"
)

st.write(
    "Upload network traffic data and identify potential "
    "malicious activity using trained machine learning models."
)

st.divider()


# --------------------------------------------------
# 5. SYSTEM OVERVIEW
# --------------------------------------------------

st.header("System Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Classification Classes", "10")

with col2:
    st.metric("ML Algorithms", "3")

with col3:
    st.metric("Dataset", "CIC-IDS2017")

st.info(
    "Upload a network traffic CSV to begin the intrusion detection process."
)

st.divider()


# --------------------------------------------------
# 6. NETWORK TRAFFIC UPLOAD
# --------------------------------------------------

st.header("📂 Network Traffic Analysis")

st.write(
    "Upload a CSV file containing network traffic flow features "
    "to classify the traffic using a trained ML model."
)

uploaded_file = st.file_uploader(
    "Choose a network traffic CSV file",
    type=["csv"]
)


# --------------------------------------------------
# 7. MODEL SELECTION
# --------------------------------------------------

model_name = st.selectbox(
    "Select Machine Learning Model",
    [
        "Decision Tree",
        "Random Forest",
        "Extra Trees"
    ]
)


# --------------------------------------------------
# 8. PROCESS UPLOADED CSV
# --------------------------------------------------

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        # Clean column names
        df.columns = df.columns.str.strip()

        st.subheader("Uploaded Dataset")

        st.write(f"Total records: {len(df):,}")
        st.write(f"Total columns: {len(df.columns)}")

        st.dataframe(
            df.head(5),
            use_container_width=True
        )

        # Selected model
        model = models[model_name]

        # Expected features
        required_features = list(model.feature_names_in_)

        # Check duplicate columns
        if df.columns.duplicated().any():
            st.error(
                "The uploaded CSV contains duplicate column names."
            )
            st.stop()

        # Check missing features
        missing_features = [
            feature
            for feature in required_features
            if feature not in df.columns
        ]

        if missing_features:

            st.error(
                f"The uploaded file is missing "
                f"{len(missing_features)} required features."
            )

            st.write("Missing features:")
            st.write(missing_features)

            st.info(
                "Please upload a CIC-IDS2017-compatible CSV "
                "containing all 68 required features."
            )

            st.stop()

        # Select features in training order
        X = df[required_features].copy()

        # Convert features to numeric
        for column in required_features:
            X[column] = pd.to_numeric(
                X[column],
                errors="coerce"
            )

        # Handle infinite values
        X = X.replace([np.inf, -np.inf], np.nan)

        # Identify valid rows
        valid_rows = X.notna().all(axis=1)

        invalid_count = int((~valid_rows).sum())

        X_valid = X.loc[valid_rows]

        if X_valid.empty:
            st.error("No valid numeric records were found.")
            st.stop()

        if invalid_count > 0:
            st.warning(
                f"{invalid_count:,} rows with missing, "
                "non-numeric or infinite values were excluded."
            )

        # --------------------------------------------------
        # 9. RUN PREDICTIONS
        # --------------------------------------------------

        if st.button(
            "🚀 Analyse Network Traffic",
            type="primary"
        ):

            with st.spinner("Analysing network traffic..."):

                predictions = model.predict(X_valid)

                results = df.loc[valid_rows].copy()

                results["Predicted_Label"] = predictions

            # --------------------------------------------------
            # 10. DISPLAY PREDICTION SUMMARY
            # --------------------------------------------------

            st.success("Network traffic analysis completed!")

            st.subheader("Prediction Summary")

            total_records = len(results)

            attack_records = int(
                (results["Predicted_Label"] != "BENIGN").sum()
            )

            benign_records = int(
                (results["Predicted_Label"] == "BENIGN").sum()
            )

            metric1, metric2, metric3 = st.columns(3)

            metric1.metric(
                "Records Analysed",
                f"{total_records:,}"
            )

            metric2.metric(
                "Benign Records",
                f"{benign_records:,}"
            )

            metric3.metric(
                "Potential Attack Records",
                f"{attack_records:,}"
            )

            # --------------------------------------------------
            # 11. CLASS DISTRIBUTION
            # --------------------------------------------------

            st.subheader("Traffic Classification Distribution")

            distribution = (
                results["Predicted_Label"]
                .value_counts()
                .rename_axis("Traffic Class")
                .reset_index(name="Number of Records")
            )

            st.dataframe(
                distribution,
                use_container_width=True
            )

            st.bar_chart(
                distribution.set_index("Traffic Class")
            )

            # --------------------------------------------------
            # 12. MODEL PERFORMANCE EVALUATION
            # --------------------------------------------------

            if "Label" in results.columns:

                st.divider()

                st.subheader("📊 Model Performance Evaluation")

                actual = results["Label"].astype(str).str.strip()
                predicted = results["Predicted_Label"]

                accuracy = accuracy_score(actual, predicted)

                precision = precision_score(
                    actual,
                    predicted,
                    average="macro",
                    zero_division=0
                )

                recall = recall_score(
                    actual,
                    predicted,
                    average="macro",
                    zero_division=0
                )

                f1 = f1_score(
                    actual,
                    predicted,
                    average="macro",
                    zero_division=0
                )

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Accuracy",
                    f"{accuracy * 100:.2f}%"
                )

                col2.metric(
                    "Macro Precision",
                    f"{precision * 100:.2f}%"
                )

                col3.metric(
                    "Macro Recall",
                    f"{recall * 100:.2f}%"
                )

                col4.metric(
                    "Macro F1-Score",
                    f"{f1 * 100:.2f}%"
                )

                # Classification report
                st.subheader("Classification Report")

                report = classification_report(
                    actual,
                    predicted,
                    labels=model.classes_,
                    output_dict=True,
                    zero_division=0
                )

                report_df = pd.DataFrame(report).transpose()

                st.dataframe(
                    report_df,
                    use_container_width=True
                )

                # Confusion matrix
                st.subheader("Confusion Matrix")

                cm = confusion_matrix(
                    actual,
                    predicted,
                    labels=model.classes_
                )

                cm_df = pd.DataFrame(
                    cm,
                    index=model.classes_,
                    columns=model.classes_
                )

                st.dataframe(
                    cm_df,
                    use_container_width=True
                )

            else:

                st.info(
                    "No actual Label column found. "
                    "Predictions are available, but accuracy "
                    "cannot be calculated for this file."
                )

            # --------------------------------------------------
            # 13. DETAILED PREDICTIONS
            # --------------------------------------------------

            st.subheader("Detailed Prediction Results")

            st.dataframe(
                results.head(100),
                use_container_width=True
            )

            st.caption(
                "Showing the first 100 records. "
                "Download the complete results below."
            )

            # --------------------------------------------------
            # 14. DOWNLOAD RESULTS
            # --------------------------------------------------

            csv_data = results.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="⬇️ Download Prediction Results",
                data=csv_data,
                file_name="NIDS_Prediction_Results.csv",
                mime="text/csv"
            )

    except Exception as error:

        st.error(
            f"An error occurred while processing the dataset: {error}"
        )


# --------------------------------------------------
# 15. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "NIDS | Machine Learning Based Network Intrusion Detection "
    "| CIC-IDS2017"
)

st.caption(
    "This application performs offline CSV-based flow classification. "
    "It does not capture live network packets."
)
