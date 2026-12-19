from config import GRAPHS
from data.paper_reference_values import MODELS, VAD, METRIC_NAMES, WINDOW_ACCURACY
from src.image_utils import canvas, save, footer, get_font, BLUE, NAVY, GRID, TEXT, MUTED, RED
from PIL import ImageDraw

def bar_chart(path,title,labels,values,ymax=100):
    w,h=1200,760; im,d=canvas(title,'Paper-reported summary values',w,h); left,right,top,bottom=125,1120,165,610
    for tick in range(0,ymax+1,20):
        y=bottom-(tick/ymax)*(bottom-top); d.line((left,y,right,y),fill=GRID,width=2); d.text((left-18,y),f'{tick}%',font=get_font(13),fill=MUTED,anchor='rm')
    slot=(right-left)/len(values); bw=min(130,slot*.55)
    for i,(lab,val) in enumerate(zip(labels,values)):
        x=left+i*slot+(slot-bw)/2; bh=(val/ymax)*(bottom-top); y=bottom-bh
        d.rounded_rectangle((x,y,x+bw,bottom),radius=10,fill=BLUE)
        d.text((x+bw/2,y-24),f'{val:.2f}%',font=get_font(17,True),fill=NAVY,anchor='mm')
        d.multiline_text((x+bw/2,bottom+20),'\n'.join(lab.split(' ')),font=get_font(13),fill=TEXT,align='center',spacing=3)
    footer(d,w,h); save(im,GRAPHS/path)

def line_chart(path,title,labels,values):
    w,h=1200,760; im,d=canvas(title,'Paper-reported signal-window accuracy',w,h); left,right,top,bottom=125,1120,165,610
    for tick in range(0,101,20):
        y=bottom-tick/100*(bottom-top); d.line((left,y,right,y),fill=GRID,width=2); d.text((left-18,y),f'{tick}%',font=get_font(13),fill=MUTED,anchor='rm')
    pts=[]
    for i,(lab,val) in enumerate(zip(labels,values)):
        x=left+i*(right-left)/max(1,len(values)-1); y=bottom-val/100*(bottom-top); pts.append((x,y))
        d.ellipse((x-8,y-8,x+8,y+8),fill=RED,outline='white',width=2); d.text((x,y-28),f'{val:.1f}%',font=get_font(16,True),fill=NAVY,anchor='mm'); d.text((x,bottom+22),lab,font=get_font(14),fill=TEXT,anchor='mt')
    d.line(pts,fill=BLUE,width=5); footer(d,w,h); save(im,GRAPHS/path)

def build_charts():
    bar_chart('01_model_accuracy_comparison.png','EEG / ECG / Fusion Accuracy',list(MODELS),[v['accuracy'] for v in MODELS.values()])
    bar_chart('02_average_vad_metrics.png','Average VAD Performance',METRIC_NAMES,VAD['Average'])
    for idx,metric in enumerate(METRIC_NAMES):
        bar_chart(f'vad_{metric.lower().replace("-","_")}.png',f'VAD Comparison — {metric}',list(VAD)[:3],[VAD[k][idx] for k in list(VAD)[:3]])
    bar_chart('04_modality_accuracy.png','Model Accuracy Comparison',list(MODELS),[v['accuracy'] for v in MODELS.values()])
    line_chart('05_signal_window_accuracy.png','Accuracy by Signal Window',list(WINDOW_ACCURACY),list(WINDOW_ACCURACY.values()))
