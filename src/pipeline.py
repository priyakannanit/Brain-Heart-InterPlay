from config import OUTPUTS,TABLES,GRAPHS,CONFUSION,ROC,REPORTS,COMPARISONS
from src.console import banner
from src.table_builder import build_tables
from src.svg_charts import build_charts
from src.demo_diagnostics import build_diagnostics
from src.report_builder import build_report
from data.paper_reference_values import MODELS,VAD,METRIC_NAMES

def run_pipeline():
    banner()
    for p in [OUTPUTS,TABLES,GRAPHS,CONFUSION,ROC,REPORTS,COMPARISONS]: p.mkdir(parents=True,exist_ok=True)
    print('[1/5] Building paper-reference tables...'); build_tables()
    print('[2/5] Creating separate SVG charts...'); build_charts()
    print('[3/5] Creating clearly labelled illustrative diagnostic figures...'); build_diagnostics()
    print('[4/5] Writing reports...'); build_report()
    print('[5/5] Final reference summary...')
    print('\nMODEL ACCURACY ')
    for name,m in MODELS.items(): print(f"  {name:<28} {m['accuracy']:>6.2f}%")
    print('\nAVERAGE VAD METRICS ')
    for metric,val in zip(METRIC_NAMES,VAD['Average']): print(f'  {metric:<16} {val:>6.1f}%')
    print('\nCompleted. Outputs saved in:',OUTPUTS)
    print('Open outputs/tables/results_dashboard.html in a browser to view the tables.')
    print('NOTE: Confusion matrices / ROC images are synthetic illustrations, not real evaluation.')
