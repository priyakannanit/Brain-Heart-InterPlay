"""Values transcribed from the research paper, kept separate from demos."""
MODELS = {
    "EEG-only CNN": {"accuracy": 82.21},
    "ECG-only CNN": {"accuracy": 85.62},
    "EEG + ECG Fusion CNN": {"accuracy": 95.00},
}
METRIC_NAMES = ["Accuracy", "Precision", "Recall", "Specificity", "F1-score", "AUC"]
VAD = {
    "Valence":   [95.0, 94.2, 94.8, 95.3, 94.5, 96.1],
    "Arousal":   [95.1, 94.6, 95.0, 95.5, 94.8, 96.4],
    "Dominance": [94.3, 93.8, 94.1, 94.7, 93.9, 95.6],
    "Average":   [94.8, 94.2, 94.6, 95.1, 94.4, 96.0],
}
# The source paper's reported window values are reproduced as supplied in the earlier project.
# Verify these against the final paper table before formal publication.
WINDOW_ACCURACY = {"30 seconds": 95.0, "20 seconds": 94.2, "10 seconds": 93.4, "1 second": 92.1}
