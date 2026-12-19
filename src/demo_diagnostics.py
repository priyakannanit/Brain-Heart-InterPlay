"""Creates illustrative diagnostic plots consistent with reported aggregate values.
The confusion counts and ROC coordinates are constructed for visualization; they are
not recovered from the paper and are not outputs of model predictions.
"""
from config import CONFUSION, ROC
from data.paper_reference_values import MODELS, VAD
from src.image_utils import canvas, save, footer, get_font, BLUE, NAVY, GRID, TEXT, MUTED
from PIL import ImageDraw

def matrix_for_accuracy(acc,total=10000):
    correct=round(total*acc/100); wrong=total-correct
    # Balanced illustrative classes; distribute errors approximately evenly.
    tn=correct//2; tp=correct-tn; fp=wrong//2; fn=wrong-fp
    return [[tn,fp],[fn,tp]]

def draw_matrix(draw,x,y,mat,title,cell=105):
    draw.text((x+cell, y-42),title,font=get_font(17,True),fill=NAVY,anchor='mm')
    draw.text((x+cell, y-16),'Predicted 0        Predicted 1',font=get_font(11),fill=MUTED,anchor='mm')
    mx=max(max(r) for r in mat)
    for r in range(2):
        for c in range(2):
            v=mat[r][c]; intensity=v/mx
            color=(int(237-65*intensity),int(245-42*intensity),int(251-18*intensity))
            xx=x+c*cell; yy=y+r*cell
            draw.rectangle((xx,yy,xx+cell-4,yy+cell-4),fill=color,outline='white',width=3)
            draw.text((xx+(cell-4)/2,yy+40),f'{v:,}',font=get_font(19,True),fill=NAVY,anchor='mm')
            draw.text((xx+(cell-4)/2,yy+68),f'{v/10000*100:.1f}% of N',font=get_font(10),fill=TEXT,anchor='mm')
    draw.text((x-18,y+cell), 'Actual 0 / 1',font=get_font(10),fill=MUTED,anchor='rm')

def build_confusion_matrices():
    w,h=1320,820; im,d=canvas('Confusion Matrix Comparison','Illustrative 2-class matrices scaled to the paper-reported model accuracies',w,h)
    starts=[90,475,860]
    for (name,metrics),x in zip(MODELS.items(),starts):
        mat=matrix_for_accuracy(metrics['accuracy']); draw_matrix(d,x,260,mat,name,145)
        d.text((x+140,595),f'Accuracy reference: {metrics["accuracy"]:.2f}%',font=get_font(14,True),fill=NAVY,anchor='mm')
    d.text((w//2,680),'Illustrative class balance and error allocation; not original paper counts or model predictions.',font=get_font(13),fill=(160,75,48),anchor='mm')
    footer(d,w,h,'Interpret as a visualization example only; genuine matrices require sample-level true and predicted labels.')
    save(im,CONFUSION/'01_model_confusion_matrix_comparison.png')
    for name,m in MODELS.items():
        im,d=canvas(f'{name} — Confusion Matrix','Illustrative matrix scaled to reported accuracy'); mat=matrix_for_accuracy(m['accuracy']); draw_matrix(d,430,220,mat,name,170)
        d.text((600,620),f'Reference accuracy: {m["accuracy"]:.2f}%',font=get_font(17,True),fill=NAVY,anchor='mm')
        footer(d,1200,760,'Illustrative counts only; not paper-provided confusion counts or measured predictions.')
        save(im,CONFUSION/(name.lower().replace(' ','_').replace('+','and')+'_confusion_matrix.png'))

def roc_points(auc,n=101):
    # A smooth illustrative ROC shape with approximate area equal to the supplied AUC.
    # TPR = FPR**a has area 1/(a+1), so a=(1/AUC)-1.
    a=max(0.001,(1.0-auc)/auc); pts=[]
    for i in range(n):
        fpr=i/(n-1); tpr=(fpr**a) if fpr>0 else 0.0; pts.append((fpr,tpr))
    return pts

def draw_roc(draw,box,auc,label,color):
    x0,y0,x1,y1=box; draw.line((x0,y1,x1,y0),fill=(175,185,195),width=2)
    pts=[]
    for fpr,tpr in roc_points(auc): pts.append((x0+fpr*(x1-x0),y1-tpr*(y1-y0)))
    draw.line(pts,fill=color,width=4)
    draw.text((x0+12,y0+8),f'{label}: AUC {auc:.3f}',font=get_font(13,True),fill=color)

def build_roc_curves():
    # VAD AUC values are reported in the paper; plotted curve shapes are illustrative.
    w,h=1200,760; im,d=canvas('ROC Curve Comparison — VAD Dimensions','Illustrative ROC shapes parameterized by paper-reported AUC values',w,h)
    x0,y0,x1,y1=145,180,1040,610
    for tick in range(0,101,20):
        xx=x0+tick/100*(x1-x0); yy=y1-tick/100*(y1-y0)
        d.line((xx,y0,xx,y1),fill=GRID,width=1); d.line((x0,yy,x1,yy),fill=GRID,width=1)
        d.text((xx,y1+18),str(tick),font=get_font(11),fill=MUTED,anchor='mt'); d.text((x0-18,yy),str(tick),font=get_font(11),fill=MUTED,anchor='rm')
    colors=[(48,112,168),(193,91,68),(63,139,108)]
    for (dim,vals),color in zip(list(VAD.items())[:3],colors): draw_roc(d,(x0,y0,x1,y1),vals[5]/100,dim,color)
    d.text(((x0+x1)//2,y1+58),'False Positive Rate (%)',font=get_font(15,True),fill=TEXT,anchor='mm')
    d.text((52,(y0+y1)//2),'True Positive Rate (%)',font=get_font(14,True),fill=TEXT,anchor='mm')
    d.text((w//2,690),'ROC coordinates are illustrative curves, not original paper coordinates or model score outputs.',font=get_font(12),fill=(160,75,48),anchor='mm')
    footer(d,w,h,'AUC labels reproduce reported summary values; curve geometry is illustrative.')
    save(im,ROC/'01_vad_roc_comparison.png')
    for dim,vals in list(VAD.items())[:3]:
        im,d=canvas(f'{dim} — ROC Curve','Illustrative curve parameterized by reported AUC'); draw_roc(d,(160,170,1040,610),vals[5]/100,dim,BLUE)
        d.text((600,680),'Reported AUC: '+f'{vals[5]:.1f}%'+' | Curve coordinates are illustrative.',font=get_font(13),fill=(160,75,48),anchor='mm')
        footer(d,1200,760,'Not an ROC curve calculated from model prediction scores.')
        save(im,ROC/(dim.lower()+'_roc_curve.png'))
