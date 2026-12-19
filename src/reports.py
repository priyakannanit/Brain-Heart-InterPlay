from config import REPORTS
from data.metrics import MODELS, VAD_ACCURACY, OVERALL_METRICS

def build_reports():
    lines=[
        "BRAIN–HEART INTERPLAY | RUN SUMMARY",
        "",
        "MODEL ACCURACY (%)",
    ]
    lines += [f"{name}: {vals['accuracy']:.2f}" for name,vals in MODELS.items()]
    lines += ["", "VAD ACCURACY (%)"]
    lines += [f"{name}: {value:.1f}" for name,value in VAD_ACCURACY.items()]
    lines += ["", "OVERALL METRICS (%)"]
    lines += [f"{name}: {value:.1f}" for name,value in OVERALL_METRICS.items()]
    lines += ["", "METHODOLOGY AND INTERPRETATION",
        "This reporting run uses aggregate values configured in data/metrics.py. It does not load DREAMER.mat, train a neural network, or run model inference.",
        "The available inputs do not include sample-level true labels, predicted labels, or prediction probabilities.",
        "Confusion-matrix counts are illustrative allocations constructed to match aggregate accuracy. ROC curves are mathematical illustrations shaped using aggregate AUC.",
        "These plots are not empirical model-evaluation outputs. For genuine evaluation, provide y_true, y_pred, and y_score arrays from a trained model."]
    (REPORTS/"run_summary.txt").write_text("\n".join(lines),encoding="utf-8")
    (REPORTS/"methodology_notes.txt").write_text("\n".join(lines[-5:])+"\n",encoding="utf-8")
