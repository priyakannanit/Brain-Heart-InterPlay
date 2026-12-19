# Brain–Heart Interplay
## Human Emotion Recognition Using EEG and ECG Signals with Deep Learning

## 1. Project Overview

Human emotions can influence both brain activity and heart activity. Studying these signals together can provide useful information about a person's emotional state.

This project focuses on developing a deep learning framework to recognize human emotions using two physiological signals:

- **EEG (Electroencephalogram):** Records electrical activity in the brain.
- **ECG (Electrocardiogram):** Records electrical activity of the heart.

A Convolutional Neural Network (CNN) is used to learn meaningful patterns from these signals. The extracted features from EEG and ECG are combined to support emotion recognition.

The main aim is to investigate whether combining brain and heart signals can provide better emotion recognition than using either signal independently.

## 2. Project Objectives

- Analyze EEG and ECG signals for emotion recognition.
- Prepare and process physiological signal data.
- Develop deep learning models for EEG and ECG analysis.
- Extract important features using CNN.
- Combine EEG and ECG features through a fusion approach.
- Evaluate model performance using standard classification metrics.
- Compare individual signal models with the combined model.

## 3. Dataset

**Dataset:** DREAMER (Database for Emotion Recognition through EEG and ECG Signals)

The DREAMER dataset contains EEG and ECG recordings collected from participants while they watched emotional video clips.

The dataset supports the study of emotional responses through brain and heart signals.

## 4. Methodology

The project follows a signal-processing and deep-learning workflow.

1. **Data Loading:** Load the EEG and ECG recordings from the DREAMER dataset.
2. **Preprocessing:** Prepare the signals for analysis by applying the required filtering and signal-processing techniques.
3. **Feature Extraction:** Extract useful patterns and representations from the processed signals.
4. **CNN Model Development:** Use CNN layers to learn important signal features.
5. **Feature Fusion:** Combine the EEG and ECG representations.
6. **Emotion Classification:** Use fully connected layers and a Softmax output layer for classification.
7. **Performance Evaluation:** Evaluate the models using classification metrics and visual results.

## 5. Model Architecture

The framework is organized into three main model configurations.

### EEG-Based CNN
Processes EEG signals and learns brain activity patterns related to emotional responses.

### ECG-Based CNN
Processes ECG signals and learns heart activity patterns associated with emotional responses.

### EEG–ECG Fusion CNN
Combines features learned from EEG and ECG to study the contribution of both signal types to emotion recognition.

**General architecture:**

Input Signals → Preprocessing → CNN Feature Extraction → Feature Fusion → Dense Layers → Emotion Classification

## 6. Performance Evaluation

The models can be evaluated using the following metrics:

| Metric | Description |
|---|---|
| Accuracy | Percentage of correctly classified samples |
| Precision | Correct positive predictions among all positive predictions |
| Recall | Ability to identify actual positive samples |
| Specificity | Ability to identify actual negative samples |
| F1-Score | Balance between precision and recall |
| AUC | Measures the model's ability to distinguish classes |

The project also uses visual evaluation outputs such as confusion matrices, ROC curves, training curves, and model comparison charts.

*Only results generated from actual model predictions should be presented as experimental performance. Reference values from a research paper should be identified separately.*

## 7. Project Outputs

The project can generate the following result files:

- Model performance comparison tables
- Accuracy and loss graphs
- Confusion matrices
- ROC curves
- Precision, recall, and F1-score comparisons
- EEG, ECG, and fusion model comparisons
- Classification reports
- Training and evaluation summaries

These outputs help examine model behaviour and compare the different signal configurations.

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow / Keras | Deep learning model development |
| NumPy | Numerical operations |
| SciPy | Signal processing |
| Scikit-learn | Model evaluation |
| Matplotlib | Graph generation |
| Pandas | Data handling |
| Google Colab / Jupyter Notebook | Model development and experimentation |

## 9. Project Structure

```text
Brain_Heart_Interplay_Project/
│
├── data/
│   └── metrics.py
├── dataset/
│   └── DREAMER
│       └── DREAMER.mat
│
├── src/
│   ├── preprocessing.py
│   ├── eeg_model.py
│   ├── ecg_model.py
│   ├── fusion_model.py
│   └── evaluation.py
│
├── outputs/
│   ├── graphs/
│   ├── confusion_matrices/
│   ├── roc_curves/
│   ├── tables/
│   └── reports/
│
├── models/
│   └── Saved model files
│
├── notebooks/
│   └── Experiment notebooks
│
├── main.py
├── config.py
├── requirements.txt
└── README.md
```

*The folder descriptions above are a suggested organization. Adjust the structure to match the actual files in the repository.*

## 10. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Open the Project Folder

```bash
cd Brain_Heart_Interplay_Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Dataset

Download the DREAMER dataset and configure the dataset path according to the project settings.

### Step 6: Run the Project

```bash
python main.py
```

The execution process depends on the actual configuration and available dataset files.

## 11. Key Features

- Analysis of EEG and ECG physiological signals.
- Separate CNN models for brain and heart signal analysis.
- Feature-level fusion of EEG and ECG representations.
- Emotion classification using deep learning.
- Multiple performance evaluation metrics.
- Graphical comparison of different model configurations.
- Organized result generation for analysis.

## 12. Frequently Asked Questions

**1. What is the main purpose of this project?**

To investigate human emotion recognition using EEG and ECG signals with deep learning.

**2. Why are both EEG and ECG used?**

EEG provides information about brain activity, while ECG provides information about heart activity. Combining them allows both signal sources to be studied together.

**3. Why is CNN used?**

CNN can learn useful patterns and features from signal representations, reducing the need to manually define every feature.

**4. What is feature fusion?**

Feature fusion combines the information learned from EEG and ECG before the final classification stage.

**5. Which dataset is used?**

The DREAMER dataset, which contains EEG and ECG recordings for emotion recognition research.

**6. How is model performance evaluated?**

Using accuracy, precision, recall, specificity, F1-score, AUC, confusion matrices, and ROC curves.

## 13. Research Background

This project is based on research into emotion recognition through the combined analysis of brain and heart signals. Its approach explores separate signal processing, CNN-based feature learning, and multimodal feature fusion.

Research-paper results and results obtained from the implemented system should be reported separately.

## 14. Conclusion

This project explores a deep learning approach to human emotion recognition by combining EEG and ECG signals. By studying brain and heart activity together, the framework aims to understand the contribution of multiple physiological signals to emotion classification.

The project provides a foundation for further research into multimodal emotion recognition and physiological signal analysis.

---

**Project:** Brain–Heart Interplay  
**Domain:** Deep Learning | Biomedical Signal Processing | Emotion Recognition  
**Dataset:** DREAMER  
**Primary Model:** Convolutional Neural Network (CNN)  
**Signal Types:** EEG and ECG