from config import GRAPHS
from data.metrics import MODELS, VAD_ACCURACY, OVERALL_METRICS
from src.graphics import canvas, save, font, axes, BLUE, NAVY, TEXT, MUTED, GRID, ORANGE, GREEN

def bar_chart(filename, title, labels, values, colors=None):
    im,d = canvas(title)
    box=(130,155,1120,610); axes(d,box,100)
    x0,y0,x1,y1=box
    slot=(x1-x0)/len(values); bw=min(150,slot*0.58)
    palette=colors or [BLUE]*len(values)
    for i,(lab,val) in enumerate(zip(labels,values)):
        x=x0+i*slot+(slot-bw)/2
        y=y1-(val/100)*(y1-y0)
        d.rounded_rectangle((x,y,x+bw,y1),radius=9,fill=palette[i%len(palette)])
        d.text((x+bw/2,y-24),f"{val:.2f}%",fill=NAVY,font=font(16,True),anchor="mm")
        d.multiline_text((x+bw/2,y1+18),lab.replace(" + "," +\n").replace(" CNN"," CNN"),fill=TEXT,font=font(13),anchor="ma",align="center")
    save(im,GRAPHS/filename)

def line_chart(filename,title,labels,values):
    im,d=canvas(title)
    box=(130,155,1120,610); axes(d,box,100)
    x0,y0,x1,y1=box; pts=[]
    for i,(lab,val) in enumerate(zip(labels,values)):
        x=x0+i*(x1-x0)/max(1,len(values)-1); y=y1-(val/100)*(y1-y0); pts.append((x,y))
        d.ellipse((x-8,y-8,x+8,y+8),fill=ORANGE,outline="white",width=2)
        d.text((x,y-25),f"{val:.1f}%",fill=NAVY,font=font(15,True),anchor="mm")
        d.text((x,y1+18),lab,fill=TEXT,font=font(13),anchor="mt")
    if len(pts)>1: d.line(pts,fill=BLUE,width=5)
    save(im,GRAPHS/filename)

def build_charts():
    bar_chart("01_model_accuracy_comparison.png","Model Accuracy Comparison",
              list(MODELS),[v["accuracy"] for v in MODELS.values()])
    bar_chart("02_vad_accuracy_comparison.png","VAD Accuracy Comparison",
              list(VAD_ACCURACY),list(VAD_ACCURACY.values()),[BLUE,ORANGE,GREEN])
    bar_chart("03_overall_metrics.png","Overall Performance Metrics",
              list(OVERALL_METRICS),list(OVERALL_METRICS.values()))
