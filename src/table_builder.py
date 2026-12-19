import csv
from config import TABLES
from data.paper_reference_values import MODELS, VAD, METRIC_NAMES, WINDOW_ACCURACY

def write_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w=csv.writer(f); w.writerow(headers); w.writerows(rows)

def build_tables():
    TABLES.mkdir(parents=True, exist_ok=True)
    rows=[]
    for model, metrics in MODELS.items(): rows.append([model, metrics["accuracy"], "Paper-reported reference"])
    write_csv(TABLES/"01_model_accuracy.csv", ["Model","Accuracy (%)","Value type"], rows)
    rows=[]
    for dim, vals in VAD.items(): rows.append([dim]+vals+["Paper-reported reference"])
    write_csv(TABLES/"02_vad_metrics.csv", ["Dimension"]+METRIC_NAMES+["Value type"], rows)
    rows=[[k,v,"Paper-reported reference"] for k,v in WINDOW_ACCURACY.items()]
    write_csv(TABLES/"03_window_accuracy.csv", ["Signal window","Accuracy (%)","Value type"], rows)
    rows=[]
    for model, m in MODELS.items(): rows.append([model,"Accuracy",m["accuracy"],"Paper-reported"])
    for dim, vals in VAD.items():
        for name,val in zip(METRIC_NAMES,vals): rows.append([dim,name,val,"Paper-reported"])
    write_csv(TABLES/"04_master_results.csv", ["Model / VAD dimension","Metric","Value (%)","Source type"], rows)
    # Human-readable HTML tables for convenient viewing in a browser.
    html=['<!doctype html><html><head><meta charset="utf-8"><title>Tables</title>',
          '<style>body{font:15px Arial;margin:32px;color:#182433}h1,h2{color:#17365d}table{border-collapse:collapse;width:100%;margin:12px 0 28px}th,td{border:1px solid #ccd5df;padding:9px;text-align:left}th{background:#eaf0f7}caption{text-align:left;font-weight:bold;padding:8px 0}.note{padding:12px;background:#fff5dc;border-left:4px solid #d49b22}</style></head><body>',
          '<h1>Brain–Heart Interplay </h1>',
          ]
    def add_table(title, headers, data):
        html.append(f'<h2>{title}</h2><table><tr>'+''.join(f'<th>{h}</th>' for h in headers)+'</tr>')
        for row in data: html.append('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>')
        html.append('</table>')
    add_table('Model accuracy', ['Model','Accuracy (%)','Value type'], rows[:0]+[[k,v['accuracy'],'Paper-reported'] for k,v in MODELS.items()])
    add_table('VAD metrics', ['Dimension']+METRIC_NAMES, [[k]+v for k,v in VAD.items()])
    add_table('Signal-window accuracy', ['Window','Accuracy (%)'], [[k,v] for k,v in WINDOW_ACCURACY.items()])
    html.append('</body></html>')
    (TABLES/"results_dashboard.html").write_text('\n'.join(html),encoding='utf-8')
