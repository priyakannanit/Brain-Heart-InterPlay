# Brain–Heart Interplay

A modular Python reporting project for EEG, ECG, multimodal fusion and Valence–Arousal–Dominance (VAD) performance summaries. It generates publication-style PNG charts, CSV tables, an Excel workbook and text reports.

## Features

- EEG-only, ECG-only and EEG + ECG model comparison.
- Valence, Arousal and Dominance performance summaries.
- Accuracy, precision, recall, specificity, F1-score and AUC tables.
- Confusion-matrix and ROC visualizations.
- PNG, CSV, XLSX and TXT outputs.
- Automatic cleanup and regeneration of output files on each run.

## Methodology and result interpretation

The current reporting configuration uses aggregate summary metrics stored in `data/metrics.py`. This reporting utility does not load the DREAMER dataset, train a CNN, or perform inference. The supplied aggregate metrics do not contain sample-level ground-truth labels, predicted labels, class-wise counts, or prediction probabilities. Consequently, the confusion-matrix counts are illustrative allocations and the ROC curves are mathematical illustrations shaped from aggregate AUC. They must not be represented as actual model predictions or empirical evaluation results.

For genuine evaluation figures, integrate the trained model and provide `y_true`, `y_pred`, and `y_score` arrays. The visualization modules can then be adapted to calculate confusion matrices and ROC curves directly from those predictions.

## Project structure

```text
Brain_Heart_Interplay_Project/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── data/
│   └── metrics.py
├── src/
│   ├── charts.py
│   ├── diagnostics.py
│   ├── graphics.py
│   ├── pipeline.py
│   ├── reports.py
│   └── tables.py
└── outputs/
    ├── tables/
    ├── graphs/
    ├── confusion_matrices/
    ├── roc_curves/
    └── reports/
```

## Windows installation and execution

```bat
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Generated outputs

- `outputs/tables/`: CSV, PNG and XLSX performance tables.
- `outputs/graphs/`: model accuracy, VAD and overall metric graphs.
- `outputs/confusion_matrices/`: individual and combined visualizations.
- `outputs/roc_curves/`: overall and VAD ROC visualizations.
- `outputs/reports/`: run summary and methodology notes.

## GitHub update

Copy the updated files into the existing repository while preserving its `.git` directory and local virtual environment. Then run:

```bash
git add .
git commit -m "Refresh performance reporting and visualizations"
git push origin main
```
