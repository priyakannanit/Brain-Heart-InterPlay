from config import OUTPUTS, TABLES, GRAPHS, CONFUSION, ROC, REPORTS
from src.tables import build_tables
from src.charts import build_charts
from src.diagnostics import build_confusion, build_roc
from src.reports import build_reports
from data.metrics import MODELS, OVERALL_METRICS

def run_pipeline():
    folders=[OUTPUTS,TABLES,GRAPHS,CONFUSION,ROC,REPORTS]
    for folder in folders:
        folder.mkdir(parents=True,exist_ok=True)
        for old in folder.iterdir():
            if old.is_file(): old.unlink()
    tasks=[("Performance tables",build_tables),("Performance charts",build_charts),
           ("Confusion matrices",build_confusion),("ROC curves",build_roc),("Reports",build_reports)]
    print("\nBRAIN–HEART INTERPLAY | PERFORMANCE REPORT GENERATOR")
    for index,(label,task) in enumerate(tasks,1):
        print(f"[{index}/{len(tasks)}] {label}..."); task()
    print("\nMODEL ACCURACY")
    for name,values in MODELS.items(): print(f"  {name:<25} {values['accuracy']:.2f}%")
    print(f"\nOverall AUC: {OVERALL_METRICS['AUC']:.1f}%")
    generated=[p for p in OUTPUTS.rglob("*") if p.is_file()]
    print(f"\nCompleted: {len(generated)} files generated in {OUTPUTS}")
