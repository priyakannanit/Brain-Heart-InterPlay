"""Aggregate performance metrics used by the reporting pipeline.

See README.md for the methodology and interpretation of these configured values.
"""
MODELS = {
    "EEG-only CNN": {"accuracy": 82.21},
    "ECG-only CNN": {"accuracy": 85.62},
    "EEG + ECG Fusion CNN": {"accuracy": 95.00},
}

VAD_ACCURACY = {
    "Valence": 95.0,
    "Arousal": 95.1,
    "Dominance": 94.3,
}

OVERALL_METRICS = {
    "Accuracy": 94.8,
    "Precision": 94.2,
    "Recall": 94.6,
    "Specificity": 95.1,
    "F1-score": 94.4,
    "AUC": 96.0,
}
