"""Project configuration. No dataset files are read."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"
TABLES = OUTPUTS / "tables"
GRAPHS = OUTPUTS / "graphs"
CONFUSION = OUTPUTS / "confusion_matrices"
ROC = OUTPUTS / "roc_curves"
REPORTS = OUTPUTS / "reports"
COMPARISONS = OUTPUTS / "comparisons"
