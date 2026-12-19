from datetime import datetime
from config import REPORTS
from data.paper_reference_values import MODELS,VAD,METRIC_NAMES

def build_reports():
    REPORTS.mkdir(parents=True,exist_ok=True)
    lines=['BRAIN–HEART INTERPLAY | OUTPUT SUMMARY','='*58,'Generated: '+datetime.now().isoformat(timespec='seconds'),'','MODEL ACCURACY ']
    for n,m in MODELS.items(): lines.append(f'{n}: {m["accuracy"]:.2f}%')
    lines += ['', 'VAD METRICS ']
    for dim,vals in VAD.items(): lines.append(dim+': '+', '.join(f'{k} {v:.1f}%' for k,v in zip(METRIC_NAMES,vals)))
    lines += ['', 'OUTPUTS GENERATED', '- PNG comparison charts and performance tables', '- Illustrative confusion matrix visualizations', '- Illustrative ROC curve visualizations', '- CSV summary tables', '', 'INTERPRETATION', 'The accuracy and VAD metrics are values reported in the reference paper.', 'The confusion matrices use an illustrative balanced-class allocation scaled to each reported accuracy.', 'The ROC curve shapes are illustrative and parameterized by the reported VAD AUC values.', 'Neither diagnostic plot is an original paper figure or a result calculated from sample-level predictions.', 'This reference-reporting run does not load DREAMER.mat, train a CNN, or run inference.', '']
    (REPORTS/'run_summary.txt').write_text('\n'.join(lines),encoding='utf-8')
    notes = "METHODOLOGY AND REPRODUCIBILITY NOTES\n\nThis utility organizes summary metrics reported in the research paper into tables and figures. It does not train or evaluate a model and does not load DREAMER.mat.\n\nThe paper summary provides aggregate accuracy and VAD metrics. It does not provide class-wise confusion counts or sample-level prediction scores / ROC coordinates. Therefore, the confusion matrices are illustrative balanced-class allocations scaled to the reported accuracies, and the ROC curves are illustrative mathematical curves parameterized by the reported AUC values. They are not original experimental outputs.\n\nFor a genuine evaluation, use the dataset, trained model, ground-truth labels, predicted labels, and prediction probabilities from the documented evaluation protocol.\n"
    (REPORTS/'methodology_notes.txt').write_text(notes,encoding='utf-8')
