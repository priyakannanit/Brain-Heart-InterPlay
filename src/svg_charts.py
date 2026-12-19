from config import GRAPHS, COMPARISONS
from data.paper_reference_values import MODELS, VAD, METRIC_NAMES, WINDOW_ACCURACY

def svg_start(w,h,title,subtitle='PAPER-REPORTED REFERENCE VALUES'):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
            '<rect width="100%" height="100%" fill="#ffffff"/>',
            f'<text x="{w/2}" y="38" text-anchor="middle" font-family="Arial" font-size="22" font-weight="bold" fill="#17365d">{title}</text>',
            f'<text x="{w/2}" y="64" text-anchor="middle" font-family="Arial" font-size="11" fill="#a04b32">{subtitle}</text>']
def save(name, parts, folder=GRAPHS):
    folder.mkdir(parents=True,exist_ok=True); parts.append('</svg>'); (folder/name).write_text('\n'.join(parts),encoding='utf-8')
def bar_chart(name,title,labels,values,ylim=100):
    w,h=920,520; p=svg_start(w,h,title); left,bottom,top=90,430,110; plot_h=bottom-top
    for tick in range(0,ylim+1,20):
        y=bottom-tick/ylim*plot_h; p.append(f'<line x1="{left}" y1="{y}" x2="870" y2="{y}" stroke="#dce3eb"/><text x="70" y="{y+4}" text-anchor="end" font-size="12" fill="#334">{tick}</text>')
    slot=760/len(values); bw=min(100,slot*.55)
    for i,(lab,val) in enumerate(zip(labels,values)):
        x=left+i*slot+(slot-bw)/2; bh=val/ylim*plot_h; y=bottom-bh
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="5" fill="#3977ad"/>')
        p.append(f'<text x="{x+bw/2}" y="{y-9}" text-anchor="middle" font-size="13" font-weight="bold" fill="#17365d">{val:.2f}%</text>')
        p.append(f'<text x="{x+bw/2}" y="{bottom+24}" text-anchor="middle" font-size="12" fill="#25364a">{lab}</text>')
    save(name,p)
def line_chart(name,title,labels,values):
    w,h=920,520;p=svg_start(w,h,title); left,right,top,bottom=100,860,110,420
    for tick in range(0,101,20):
        y=bottom-tick/100*(bottom-top);p.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" stroke="#dce3eb"/><text x="78" y="{y+4}" text-anchor="end" font-size="12">{tick}</text>')
    pts=[]
    for i,(lab,val) in enumerate(zip(labels,values)):
        x=left+i*(right-left)/max(1,len(values)-1);y=bottom-val/100*(bottom-top);pts.append((x,y))
        p.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#c05a43"/><text x="{x}" y="{y-13}" text-anchor="middle" font-size="13">{val:.1f}%</text><text x="{x}" y="{bottom+24}" text-anchor="middle" font-size="12">{lab}</text>')
    p.append('<polyline fill="none" stroke="#3977ad" stroke-width="3" points="'+' '.join(f'{x},{y}' for x,y in pts)+'"/>');save(name,p)
def build_charts():
    bar_chart('01_model_accuracy.svg','Model Accuracy Comparison',list(MODELS),[v['accuracy'] for v in MODELS.values()])
    for metric_idx,metric in enumerate(METRIC_NAMES):
        bar_chart(f'vad_{metric.lower().replace("-","_")}.svg',f'VAD — {metric}',list(VAD)[:3],[VAD[d][metric_idx] for d in list(VAD)[:3]])
    bar_chart('02_vad_average_metrics.svg','Average VAD Performance',METRIC_NAMES,VAD['Average'])
    line_chart('03_window_accuracy.svg','Accuracy by Signal Window',list(WINDOW_ACCURACY),list(WINDOW_ACCURACY.values()))
    bar_chart('04_modality_accuracy.svg','EEG / ECG / Fusion Accuracy',list(MODELS),[v['accuracy'] for v in MODELS.values()])
    # Dedicated comparison summary graphic.
    bar_chart('05_fusion_gain.svg','Model Accuracy — Paper Reference',list(MODELS),[v['accuracy'] for v in MODELS.values()])
