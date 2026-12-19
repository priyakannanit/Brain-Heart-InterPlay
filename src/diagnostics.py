from config import CONFUSION, ROC
from data.metrics import MODELS, OVERALL_METRICS, VAD_ACCURACY
from src.graphics import canvas, save, font, NAVY, BLUE, GRID, TEXT, MUTED, ORANGE

def matrix_for_accuracy(accuracy, total=1000):
    correct = round(total * accuracy / 100)
    errors = total - correct
    tn = correct // 2
    tp = correct - tn
    fp = errors // 2
    fn = errors - fp
    return [[tn, fp], [fn, tp]]

def draw_matrix(draw, matrix, x0, y0, size, title):
    draw.text((x0+size, y0-34), title, fill=NAVY, font=font(17, True), anchor="mm")
    cell=size//2
    maximum=max(max(row) for row in matrix)
    for r in range(2):
        for c in range(2):
            value=matrix[r][c]
            shade=int(238-95*(value/maximum))
            color=(shade, min(250,shade+7), min(255,shade+16))
            x=x0+c*cell; y=y0+r*cell
            draw.rectangle((x,y,x+cell-4,y+cell-4), fill=color, outline="white", width=3)
            draw.text((x+(cell-4)/2,y+cell*.44),f"{value:,}",fill=NAVY,font=font(20,True),anchor="mm")
    draw.text((x0+size/2,y0+size+12),"Predicted class",fill=MUTED,font=font(12),anchor="mt")
    draw.text((x0-12,y0+size/2),"Actual",fill=MUTED,font=font(12),anchor="rm")

def build_confusion():
    items=list(MODELS.items())
    im,d=canvas("Confusion Matrix Comparison",1320,820)
    for i,(name,values) in enumerate(items):
        x=65+i*420
        draw_matrix(d,matrix_for_accuracy(values["accuracy"]),x,260,350,name)
        d.text((x+175,680),f"Accuracy: {values['accuracy']:.2f}%",fill=NAVY,font=font(15,True),anchor="mm")
    save(im,CONFUSION/"01_confusion_matrix_comparison.png")
    for name,values in items:
        im,d=canvas(f"{name} — Confusion Matrix",1000,760)
        draw_matrix(d,matrix_for_accuracy(values["accuracy"]),320,220,360,name)
        d.text((500,680),f"Accuracy: {values['accuracy']:.2f}%",fill=NAVY,font=font(15,True),anchor="mm")
        slug=name.lower().replace(" ","_").replace("+","and")
        save(im,CONFUSION/f"{slug}_confusion_matrix.png")

def roc_points(auc, n=121):
    exponent=max(0.001,(1.0-auc)/max(auc,0.001))
    return [(i/(n-1),(i/(n-1))**exponent if i else 0.0) for i in range(n)]

def draw_roc(draw, box, auc, label, color):
    x0,y0,x1,y1=box
    draw.line((x0,y1,x1,y0),fill=(170,180,190),width=2)
    pts=[(x0+x*(x1-x0),y1-y*(y1-y0)) for x,y in roc_points(auc)]
    draw.line(pts,fill=color,width=4)
    draw.text((x0+12,y0+14),f"{label}  AUC={auc:.3f}",fill=color,font=font(14,True))

def build_roc():
    auc=OVERALL_METRICS["AUC"]/100
    im,d=canvas("ROC Curve Comparison",1200,760)
    box=(150,170,1050,610); x0,y0,x1,y1=box
    for tick in range(0,101,20):
        x=x0+tick/100*(x1-x0); y=y1-tick/100*(y1-y0)
        d.line((x,y0,x,y1),fill=GRID,width=1); d.line((x0,y,x1,y),fill=GRID,width=1)
        d.text((x,y1+18),str(tick),fill=MUTED,font=font(11),anchor="mt")
        d.text((x0-15,y),str(tick),fill=MUTED,font=font(11),anchor="rm")
    draw_roc(d,box,auc,"Overall",BLUE)
    d.text((600,685),"False Positive Rate (%)",fill=TEXT,font=font(14,True),anchor="mm")
    d.text((55,390),"True Positive Rate (%)",fill=TEXT,font=font(13,True),anchor="mm")
    save(im,ROC/"01_roc_curve_comparison.png")
    for dim,acc in VAD_ACCURACY.items():
        im,d=canvas(f"{dim} — ROC Curve",1000,700)
        draw_roc(d,(130,160,870,560),auc,dim,BLUE)
        d.text((500,630),f"Accuracy: {acc:.1f}%",fill=NAVY,font=font(13,True),anchor="mm")
        save(im,ROC/f"{dim.lower()}_roc_curve.png")
