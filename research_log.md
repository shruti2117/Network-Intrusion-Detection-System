
# Network Intrusion Detection Using Machine Learning

## Experiment 1: Initial Dataset Exploration

Dataset: CIC-IDS2017
Selected file: Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv

### Dataset dimensions
- Total records: 225,745
- Total columns: 79

### Class distribution
- DDoS: 128,027 (56.71%)
- BENIGN: 97,718 (43.29%)

### Initial data quality
- Missing values: 4
- Duplicate records: 2,633
- Integer columns: 54
- Float columns: 24
- String columns: 1

### Research objective
Develop and evaluate machine learning classifiers
for distinguishing benign and DDoS network traffic.


## Additional Data Quality Investigation

- Infinite values detected: 64
- Duplicate rows beyond first occurrences: 2,633
- Total rows involved in duplicate groups: 3,940
- BENIGN records involved in duplicate groups: 3,920
- DDoS records involved in duplicate groups: 20

### Observation
The dataset contains a small number of infinite and missing
values, along with repeated records.

Further investigation is required before selecting
the preprocessing strategy.


## Experiment 2: Initial Data Preprocessing

- Original records: 225,745
- Original features and label columns: 79
- Infinite values converted to missing values: 64
- Original missing values: 4
- Duplicate rows removed: 2,633
- Rows removed due to missing values: 30
- Final records: 223,082
- Remaining missing values: 0
- Remaining duplicate rows: 0

### Preprocessing techniques
1. Created a separate working copy.
2. Replaced positive and negative infinity with NaN.
3. Removed exact duplicate rows.
4. Removed rows containing missing values.

### Output
Friday_DDoS_cleaned.csv


## Experiment 2: Initial Data Preprocessing Results

Dataset: Friday DDoS

Original records: 225,745
Final records: 223,082
Columns: 79

### Final class distribution
- DDoS: 128,014
- BENIGN: 95,068

### Cleaning operations
- Replaced infinite values with NaN.
- Removed exact duplicate records.
- Removed rows containing missing values.
- Saved cleaned dataset as Friday_DDoS_cleaned.csv.

### Final validation
- Missing values: 0
- Duplicate records: 0

### Limitation
Only the Friday DDoS subset has been processed.
Results cannot yet be generalised to all CIC-IDS2017 attack categories.

### Constant Feature Removal

During feature inspection, 10 constant features were identified in the dataset. These features contained only one unique value across all observations and therefore provided no discriminatory information for classification.

The 10 constant features were removed, reducing the feature count from 78 to 68. The resulting dataset contains 223,082 observations and 68 numerical input features.

### Initial Model Comparison – CIC-IDS2017 DDoS Dataset

Two machine learning classifiers were trained and evaluated using an 80:20 stratified train-test split.

**Decision Tree Classifier**
- Training accuracy: 100%
- Testing accuracy: 99.9821%
- Total incorrect predictions: 8
- False positives: 5
- False negatives: 3

**Random Forest Classifier**
- Testing accuracy: 99.9910%
- Total incorrect predictions: 4
- False positives: 1
- False negatives: 3

**Observation:**

Random Forest achieved slightly higher accuracy than Decision Tree and reduced the total number of incorrect predictions from 8 to 4. Both models incorrectly classified 3 DDoS records as BENIGN.

These are preliminary results from a random split of a single DDoS dataset file. Further experiments are required to evaluate generalisation to other traffic captures.

### Cross-Attack Evaluation: PortScan Dataset

The trained Decision Tree and Random Forest models were evaluated on the CIC-IDS2017 Friday Afternoon PortScan dataset without retraining.

The PortScan dataset initially contained 286,467 records. After replacing infinite values with missing values and removing rows containing missing values, 286,096 records remained.

The same 68 input features used during model training were selected in the same order.

**Decision Tree Results:**
- Accuracy: 44.5120%
- Correctly detected PortScan records: 90
- Missed PortScan records: 158,714
- False positives: 35

**Random Forest Results:**
- Accuracy: 44.5092%
- Correctly detected PortScan records: 56
- Missed PortScan records: 158,748
- False positives: 9

**Observation:**

Both models demonstrated very poor detection performance on the unseen PortScan attack category. Although they achieved nearly 100% accuracy on the original DDoS test set, they classified almost all PortScan records as BENIGN.

This indicates that the learned decision patterns did not transfer effectively from DDoS traffic to PortScan traffic. The results highlight the importance of cross-attack evaluation and the limitations of relying exclusively on random train-test splits from a single attack dataset.

### Attack-Wise Evaluation – Combined DDoS and PortScan Dataset

The combined dataset was evaluated using a stratified 80:20 train-test split.

The test set contained:
- BENIGN: 44,472 records
- DDoS: 25,580 records
- PortScan: 31,784 records

**Attack-wise recall results:**

| Attack Category | Decision Tree | Random Forest |
|---|---:|---:|
| DDoS | 99.9805% | 99.9883% |
| PortScan | 99.9874% | 99.9906% |

**Observation:**

Both models demonstrated high recall for DDoS and PortScan traffic when trained using examples from both attack categories. Random Forest achieved slightly higher recall for both categories.

Compared with the earlier experiment, where the models were trained only on DDoS traffic, including PortScan examples during training substantially improved PortScan detection on the combined random test split.

These results are preliminary and require further validation using duplicate-aware and independent capture-based evaluation to assess generalisation.

### Day 3 – Combined Attack Detection and Duplicate Analysis

**Objective:** Train and evaluate machine learning models using a combined dataset containing BENIGN, DDoS, and PortScan traffic.

**Dataset preparation:**
- Combined DDoS and PortScan datasets.
- Converted labels into binary classes for attack detection.
- Identified 73,842 exact duplicate records.
- Removed duplicate feature combinations.
- Final dataset: 435,336 unique records.
- BENIGN: 216,628
- DDoS: 128,014
- PortScan: 90,694
- Checked for conflicting binary labels and conflicting original attack categories. No conflicts were found.

**Model evaluation:**

| Model | Overall Accuracy |
|---|---:|
| Decision Tree | 99.9874% |
| Random Forest | 99.9862% |

**Category-wise recall:**

| Category | Decision Tree | Random Forest |
|---|---:|---:|
| DDoS | 99.9883% | 99.9805% |
| PortScan | 99.9779% | 99.9669% |

**Observation:** Both models achieved very high recall on the deduplicated random test set. Decision Tree showed slightly higher recall for both attack categories.

**Limitation:** The random split contains records from the same source captures used for training. Therefore, further evaluation on independently held-out captures or days is required before claiming strong generalization.

**Conclusion:** Combined attack detection using Decision Tree and Random Forest was successfully implemented and evaluated. Duplicate analysis and category-wise evaluation were also completed.

## Day 4 — Multi-class Dataset Construction and Data Audit

### 1. Objective
The objective was to expand the binary intrusion detection dataset into a multi-class dataset containing 10 traffic categories from CIC-IDS2017.

### 2. Selected Attack Categories
The following 10 classes were selected:
- BENIGN
- DDoS
- PortScan
- Bot
- FTP-Patator
- SSH-Patator
- DoS Hulk
- DoS GoldenEye
- DoS slowloris
- DoS Slowhttptest

Low-frequency attack categories such as Infiltration, Heartbleed, XSS and SQL Injection were excluded from the initial multi-class experiment.

### 3. Dataset Construction and Cleaning
Five original CIC-IDS2017 CSV files were processed using chunk-based reading to avoid memory errors.

The combined selected dataset initially contained 1,841,846 records. After replacing infinite values with missing values and removing rows containing missing values, 1,839,758 records remained.

### 4. Duplicate and Conflicting Label Audit
A hash-based audit was conducted using the 78 traffic features, excluding the target label.

Findings:
- Total cleaned records: 1,839,758
- Unique feature combinations: 1,624,252
- Conflicting feature combinations: 90
- Records involved in conflicting combinations: 4,750

The 90 conflicting feature combinations were excluded from the primary dataset. The remaining records were deduplicated using their feature combinations.

### 5. Final Dataset
The deduplicated dataset contained 1,624,162 records across all 10 classes.

The dataset was divided using an 80:20 stratified train-test split:
- Training records: 1,299,329
- Testing records: 324,833

All 10 classes were represented in both sets.

### 6. Class Imbalance
The dataset exhibited significant class imbalance, with BENIGN traffic representing approximately 73.


## Day 5 — Model Training, Evaluation and Validation

### 1. Objective
The objective was to train and evaluate multi-class machine learning models for network intrusion detection using the prepared CIC-IDS2017 dataset.

### 2. Model Training
Two supervised machine learning algorithms were implemented:
- Decision Tree Classifier
- Random Forest Classifier

Both models used class weighting to account for class imbalance.

### 3. Model Performance

Four experiments were conducted using the original 68 features and a reduced 67-feature set without Destination Port.

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---:|---:|---:|---:|
| Decision Tree with Port | 99.9218% | 97.8270% | 97.8262% | 97.8259% |
| Random Forest with Port | 99.8923% | 96.2922% | 99.3856% | 97.5694% |
| Decision Tree without Port | 99.8990% | 97.5042% | 97.5055% | 97.5044% |
| Random Forest without Port | 99.8476% | 95.7310% | 99.2540% | 97.2004% |

### 4. Feature Importance Analysis
Destination Port was the most important feature for both models:
- Decision Tree importance: approximately 31.96%.
- Random Forest importance: approximately 9.47%.

Feature importance was also examined to understand the contribution of other network traffic attributes.

### 5. Destination Port Ablation Experiment
The Destination Port feature was removed to examine its influence on model performance.

A small reduction in performance was observed in both algorithms. This experiment demonstrated that the models continued to perform well without this feature on the existing random test split.

### 6. Cross-Day Evaluation
The four trained models were evaluated using a separately cleaned Monday BENIGN traffic dataset containing 529,481 records.

False-positive rates:
- Decision Tree with Port: 0.0399%
- Random Forest with Port: 0.0627%
- Decision Tree without Port: 0.0924%
- Random Forest without Port: 0.1887%

This experiment evaluated benign traffic from a separate capture day. It did not constitute an independent evaluation of all 10 attack classes.

### 7. Source-Level Dataset Audit
A source-aware dataset was constructed while preserving original source filenames and row positions.

The audit identified:
- 21,438 feature combinations appearing across multiple source files.
- 90 conflicting feature combinations.
- The largest source-pair overlap was between Tuesday and Wednesday, with 8,071 shared feature combinations.

The analysis also established that most selected attack categories originated from individual capture files. Therefore, the random train-test evaluation cannot establish generalization to entirely unseen attack captures.

### 8. Model Saving
Four trained models were saved in Joblib format:
- decision_tree_with_port.joblib
- random_forest_with_port.joblib
- decision_tree_without_port.joblib
- random_forest_without_port.joblib

All four saved models were successfully loaded and verified.

### 9. Outcome
Completed multi-class Decision Tree and Random Forest experiments, feature ablation, cross-day benign evaluation, source-level auditing and model serialization.

The experiments achieved high performance on the random test split. However, further validation using independent attack datasets or capture environments is necessary before making broader generalization claims.

## Day 6 – Model Validation and Hyperparameter Tuning

**Objective:** Improve and validate the Decision Tree and Random Forest models through hyperparameter tuning, class-wise evaluation, and error analysis.

### 1. Hyperparameter Tuning
Three configurations each were tested for Decision Tree and Random Forest using a stratified tuning sample of 259,866 records.

The best configurations, selected using Macro F1-score, were:

- **Decision Tree:** `max_depth=25`, `min_samples_leaf=2`, `class_weight='balanced'`.
- **Random Forest:** `n_estimators=100`, `max_depth=30`, `min_samples_leaf=2`, `class_weight='balanced'`.

### 2. Best Model Validation Results

| Metric | Decision Tree | Random Forest |
|---|---:|---:|
| Accuracy | 99.8442% | 99.7999% |
| Macro Precision | 96.7866% | 94.6131% |
| Macro Recall | 97.8804% | 98.9416% |
| Macro F1-score | 97.3231% | 96.2887% |

### 3. Final Test Evaluation
The tuned models were evaluated on the previously untouched test set containing 324,833 records.

| Metric | Tuned Decision Tree | Tuned Random Forest |
|---|---:|---:|
| Accuracy | 99.8636% | 99.8027% |
| Macro Precision | 96.7041% | 94.8445% |
| Macro Recall | 97.9114% | 99.2070% |
| Macro F1-score | 97.2810% | 96.4882% |
| Weighted F1-score | 99.8652% | 99.8154% |

### 4. Error Analysis
- Decision Tree produced 81 misclassifications on the validation sample.
- Random Forest produced 104 misclassifications.
- The Bot class remained comparatively challenging because of its limited number of samples.
- Random Forest achieved higher Bot recall, while Decision Tree provided better Bot precision.

### 5. Saved Outputs
The following files were saved:

- `results/decision_tree_tuning_results.csv`
- `results/random_forest_tuning_results.csv`
- `results/best_tuned_models_comparison.csv`
- `results/tuned_decision_tree_classification_report.csv`
- `results/tuned_random_forest_classification_report.csv`
- `results/misclassification_analysis.csv`
- `results/tuned_models_confusion_matrices.png`
- `results/tuned_decision_tree_confusion_matrix.csv`
- `results/tuned_random_forest_confusion_matrix.csv`
- `results/day6_tuned_models_final_test.csv`
- `models/tuned_decision_tree.joblib`
- `models/tuned_random_forest.joblib`

### 6. Limitations
The tuned models were trained on 207,892 records, whereas the original Day 5 models were trained on 1,299,329 records. Therefore, their performance should not be interpreted as a perfectly controlled comparison of the effect of hyperparameter tuning.

The final test set was created through a random record-level split from the same dataset sources. Consequently, the results do not establish generalization to completely unseen network captures.

Full-training-set retraining was not performed because of available memory limitations.

### Conclusion
Hyperparameter tuning and validation were completed for both models. The tuned Decision Tree achieved the higher Macro F1-score, while the tuned Random Forest achieved higher Macro Recall. Both models and their evaluation outputs were saved for further analysis.

## Day 7 – Source-Held-Out Generalization Testing

**Objective:** Evaluate whether machine learning models trained on network traffic from selected CIC-IDS2017 capture files can identify attacks in a completely held-out capture source.

### 1. Experimental Design

A source-held-out experiment was conducted using the Friday afternoon DDoS capture as the test source.

The remaining four capture files were used for training:
- Friday afternoon PortScan
- Friday morning
- Tuesday
- Wednesday

A stratified sample of 100,000 records was selected from these training sources. The training labels were converted into two categories: BENIGN and ATTACK.

The complete Friday afternoon DDoS capture, containing 225,711 records, was reserved for testing. It contained 97,686 BENIGN records and 128,025 DDoS records.

The models used 68 traffic features. Source metadata columns were excluded.

### 2. Models and Configuration

**Decision Tree**
- Maximum depth: 25
- Minimum samples per leaf: 2
- Class weight: balanced
- Random state: 42

**Random Forest**
- Number of trees: 50
- Maximum depth: 20
- Minimum samples per leaf: 2
- Class weight: balanced
- Random state: 42

Both models were trained as binary classifiers.

### 3. Evaluation Results

| Metric | Decision Tree | Random Forest |
|---|---:|---:|
| Accuracy | 78.45% | 79.16% |
| Macro Precision | 83.29% | 83.59% |
| Macro Recall | 80.98% | 81.59% |
| Macro F1-score | 78.31% | 79.06% |
| Attack Precision | 99.78% | 99.59% |
| Attack Recall | 62.14% | 63.53% |
| Attack F1-score | 76.59% | 77.57% |

### 4. Confusion Matrix Analysis

**Decision Tree**

| Actual / Predicted | BENIGN | ATTACK |
|---|---:|---:|
| BENIGN | 97,511 | 175 |
| ATTACK | 48,468 | 79,557 |

**Random Forest**

| Actual / Predicted | BENIGN | ATTACK |
|---|---:|---:|
| BENIGN | 97,352 | 334 |
| ATTACK | 46,693 | 81,332 |

The Random Forest detected more attacks but also produced more false alarms. Both models achieved high attack precision but comparatively lower attack recall.

### 5. Key Findings

- Both models experienced a substantial reduction in performance compared with the random record-level evaluation.
- Random Forest achieved slightly higher accuracy, macro F1-score and attack recall than Decision Tree.
- The models missed a considerable number of attacks in the held-out DDoS capture.
- The results indicate limited generalization to this particular unseen capture source.
- The experiment demonstrates why random train-test splits alone may not provide sufficient evidence of real-world intrusion detection performance.

### 6. Saved Files

**Models**
- `models/source_heldout_ddos_decision_tree.joblib`
- `models/source_heldout_ddos_random_forest.joblib`

**Results**
- `results/source_heldout_ddos_decision_tree.csv`
- `results/source_heldout_ddos_random_forest.csv`
- `results/source_heldout_ddos_model_comparison.csv`

### 7. Limitations

The training data consisted of a stratified sample of 100,000 records rather than the complete available training sources.

The test set contained only BENIGN and DDoS traffic. Therefore, the findings cannot establish generalization across all ten attack classes.

Furthermore, this experiment evaluates generalization to one held-out capture file, not to completely independent network environments or datasets.

### Conclusion

The source-held-out experiment revealed a noticeable gap between random-split performance and capture-level generalization. Random Forest performed slightly better than Decision Tree, although both models missed a substantial proportion of attacks. This highlights the importance of source-aware evaluation when developing network intrusion detection systems.

Day 8 – Controlled Model Comparison and Feature Ablation Study

Include:
- Training and validation dataset sizes.
- The three algorithms and their configurations.
- Controlled comparison metrics.
- Confusion matrix findings.
- Feature importance findings.
- Destination Port ablation results.
- Limitations and observations.
Don't forget to mention that all six experiments used the same validation set of 259,866 records.

Once you've updated it, tell me. We'll move towards preparing the actual research paper, including methodology, results, discussion and limitations.