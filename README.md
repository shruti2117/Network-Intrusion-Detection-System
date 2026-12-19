
# 🛡️ Network Intrusion Detection System (NIDS)

### Machine Learning-Based Multi-Class Network Traffic Classification

An ML-based Network Intrusion Detection System developed using Python and the CIC-IDS2017 dataset. The project compares Decision Tree, Random Forest, and Extra Trees classifiers to identify benign network traffic and multiple categories of cyberattacks.

## 🚀 Project Overview

This project implements a multi-class network intrusion detection framework capable of classifying network traffic into 10 categories.

It also investigates model performance through feature ablation and cross-source generalization experiments.

## 🎯 Objectives

- Develop a machine learning-based network intrusion detection system.
- Classify network traffic into 10 categories.
- Compare three tree-based machine learning algorithms.
- Analyse the importance of network traffic features.
- Investigate the impact of removing Destination Port.
- Evaluate generalization across different traffic capture sources.
- Develop a Streamlit dashboard for CSV-based traffic classification.

## 📊 Dataset

**Dataset:** CIC-IDS2017

The dataset contains benign traffic and multiple attack categories.

The final classification framework includes:

1. BENIGN
2. Bot
3. DDoS
4. DoS GoldenEye
5. DoS Hulk
6. DoS Slowhttptest
7. DoS slowloris
8. FTP-Patator
9. PortScan
10. SSH-Patator

## 🤖 Machine Learning Algorithms

- Decision Tree
- Random Forest
- Extra Trees

## 📈 Experimental Results

Controlled validation results:

| Model | Accuracy | Macro F1-Score |
|---|---:|---:|
| Decision Tree | 99.9334% | 98.34% |
| Random Forest | 99.8988% | 97.76% |
| Extra Trees | 99.7957% | 96.11% |

Decision Tree achieved the highest accuracy and macro F1-score in the controlled comparison.

Additional experiments include:

- Destination Port feature ablation.
- Class-wise performance evaluation.
- Confusion matrix analysis.
- Source-held-out DDoS and PortScan experiments.

**Note:** Random validation results should not be interpreted as evidence of generalization to unseen network environments. Source-held-out experiments revealed limitations, particularly for PortScan detection.

## 🖥️ Streamlit Dashboard

The project includes an interactive Streamlit application that supports:

- CSV file upload.
- Selection of trained ML models.
- Network traffic classification.
- Prediction distribution visualisation.
- Prediction result downloads.
- Evaluation metrics for labelled datasets.

The application performs offline CSV-based flow classification and does not capture live network packets.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib
- Jupyter Notebook
- Git and GitHub

## 📁 Project Structure

```text
NIDS/
│
├── app/
│   └── app.py
│
├── dataset/
│   └── test_sample_1000.csv
│
├── models/
│   ├── controlled_decision_tree.joblib
│   ├── controlled_random_forest.joblib
│   └── controlled_extra_trees.joblib
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_model_preparation.ipynb
│   ├── 04_multi_attack_model.ipynb
│   ├── 05_model_training.ipynb
│   ├── 06_source_aware_dataset.ipynb
│   └── 07_generalization_testing.ipynb
│
├── results/
│   ├── 01_Data_Analysis/
│   ├── 02_Model_Evaluation/
│   ├── 03_Feature_Analysis/
│   ├── 04_Ablation_Study/
│   └── 05_Generalization/
│
├── research_log.md
├── .gitignore
└── README.md
```

## ⚙️ Installation and Execution

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd NIDS
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install streamlit pandas numpy scikit-learn matplotlib seaborn joblib jupyter
```

Run the dashboard:

```bash
streamlit run app/app.py
```

Open the local URL displayed in the terminal.

## 🔬 Research and Experiments

The repository includes Jupyter notebooks documenting:

- Dataset exploration and preprocessing.
- Multi-class model preparation.
- Model training and evaluation.
- Source-aware dataset analysis.
- Cross-source generalization testing.

Experimental results, feature importance comparisons, confusion matrices and ablation study outputs are available in the `results/` directory.

## ⚠️ Limitations

- The application requires network-flow CSV files containing the expected 68 numerical features.
- It does not directly process raw PCAP files.
- It does not perform live packet capture.
- High random-split validation performance does not guarantee performance on unseen network environments.

## 👩‍💻 Author

**Shruti**

GitHub: [shruti2117](https://github.com/shruti2117)

LinkedIn: [Shruti Sharma](https://www.linkedin.com/in/shruti-bb5725384/)

---

Developed as a machine learning and cybersecurity research project.
