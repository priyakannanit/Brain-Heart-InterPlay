from pathlib import Path
from datetime import datetime
from config import REPORTS, OUTPUTS
from data.paper_reference_values import MODELS,VAD,METRIC_NAMES,WINDOW_ACCURACY

def build_report():
    REPORTS.mkdir(parents=True,exist_ok=True)
    lines=['BRAIN–HEART INTERPLAY — RUN SUMMARY','='*58,'',f'Generated: {datetime.now().isoformat(timespec="seconds")}','',
    'DATA SOURCE: Hardcoded paper-reference values supplied in the project.',
    'MODEL ACCURACY (PAPER REFERENCE)']
    for name,m in MODELS.items(): lines.append(f"  {name}: {m['accuracy']:.2f}%")
    lines+=['','VAD METRICS (PAPER REFERENCE)']
    for dim,vals in VAD.items(): lines.append('  '+dim+': '+', '.join(f'{k}={v:.1f}%' for k,v in zip(METRIC_NAMES,vals)))
    lines+=['','WINDOW ACCURACY (REFERENCE VALUES — VERIFY AGAINST PAPER)']
    for k,v in WINDOW_ACCURACY.items(): lines.append(f'  {k}: {v:.1f}%')
    lines+=['','DIAGNOSTIC FIGURES: Confusion matrices and ROC curves in this package are illustrative synthetic visualizations.','They are not calculated from class-wise paper counts, actual predictions, or DREAMER data.','Do not report illustrative counts/curves as experimental findings.','']
    (REPORTS/'run_summary.txt').write_text('\n'.join(lines),encoding='utf-8')
    (REPORTS/'methodology_and_limitations.txt').write_text("METHODOLOGY AND LIMITATIONS\n\nThis offline demonstration displays paper-reported reference values hardcoded in data/paper_reference_values.py. It does not load DREAMER.mat, train a neural network, run inference, or calculate performance from data.\n\nThe paper reference metrics include model accuracy and VAD metrics. The source does not provide the class-wise prediction counts or ROC coordinate points needed to reconstruct genuine confusion matrices or ROC curves. Therefore, the diagnostic images are synthetic illustrative examples generated only to demonstrate the visualization format. They are prominently labelled as such and must not be interpreted as actual model evaluation.\n\nBefore academic submission, cross-check every value and its definition against the final version of the paper. In particular, use the paper's exact evaluation protocol and class definitions when reporting results.\n",encoding='utf-8')
