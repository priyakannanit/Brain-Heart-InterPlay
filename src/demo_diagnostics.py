"""Illustrative diagnostics only; not reconstructed from the paper."""
from config import CONFUSION, ROC

def write_svg(path, body, title, subtitle):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="560"><rect width="100%" height="100%" fill="white"/><text x="380" y="34" text-anchor="middle" font-family="Arial" font-size="21" font-weight="bold">'+title+'</text><text x="380" y="60" text-anchor="middle" font-family="Arial" font-size="12" fill="#a04b32">'+subtitle+'</text>'+body+'</svg>',encoding='utf-8')

def confusion_matrix(name, accuracy):
    # A toy 2-class matrix is generated only to demonstrate a visualization layout.
    # Its counts are not paper results and are not model predictions.
    total=1000; correct=round(total*accuracy/100); errors=total-correct
    tn=round(correct*.51); tp=correct-tn; fp=round(errors*.52); fn=errors-fp
    vals=[[tn,fp],[fn,tp]]; maxv=max(max(r) for r in vals); cells=''
    for r,row in enumerate(vals):
        for c,v in enumerate(row):
            x=230+c*150;y=150+r*130; shade=245-round(v/maxv*95)
            cells+=f'<rect x="{x}" y="{y}" width="140" height="120" fill="rgb({shade},{shade+min(10,255-shade)},{min(255,shade+25)})" stroke="#fff" stroke-width="3"/><text x="{x+70}" y="{y+55}" text-anchor="middle" font-size="25" font-weight="bold">{v}</text><text x="{x+70}" y="{y+82}" text-anchor="middle" font-size="12">{v/total*100:.1f}% of N</text>'
    cells+='<text x="380" y="120" text-anchor="middle" font-size="14">Predicted label</text><text x="130" y="280" text-anchor="middle" font-size="14" transform="rotate(-90 130 280)">Actual label</text><text x="300" y="425" text-anchor="middle" font-size="14">Class 0</text><text x="450" y="425" text-anchor="middle" font-size="14">Class 1</text><text x="190" y="220" text-anchor="middle" font-size="14">Class 0</text><text x="190" y="350" text-anchor="middle" font-size="14">Class 1</text>'
    write_svg(CONFUSION/f'{name.lower().replace(" ","_")}_illustrative.svg',cells,f'{name} — Confusion Matrix Layout','ILLUSTRATIVE SYNTHETIC COUNTS — NOT PAPER DATA OR MODEL OUTPUT')

def roc_curve(name, auc):
    # Illustrative curve shape parameterized to look plausible; not actual ROC points.
    # Explicitly marked synthetic to prevent interpretation as measured performance.
    import math
    exponent=max(.05,(1/auc)-1) if auc>0.5 else 1.0
    points=[]
    for i in range(21):
        fpr=i/20; tpr=fpr**exponent if fpr>0 else 0
        points.append((100+560*fpr,440-330*tpr))
    poly=' '.join(f'{x:.1f},{y:.1f}' for x,y in points)
    body='<line x1="100" y1="440" x2="660" y2="110" stroke="#9aa6b2" stroke-dasharray="7 6"/><line x1="100" y1="110" x2="100" y2="440" stroke="#25364a"/><line x1="100" y1="440" x2="660" y2="440" stroke="#25364a"/>'
    body+=f'<polyline points="{poly}" fill="none" stroke="#3977ad" stroke-width="4"/><text x="380" y="500" text-anchor="middle" font-size="14">False Positive Rate</text><text x="35" y="275" text-anchor="middle" font-size="14" transform="rotate(-90 35 275)">True Positive Rate</text><text x="500" y="95" font-size="15">Reference AUC: {auc:.3f}</text>'
    write_svg(ROC/f'{name.lower().replace(" ","_")}_illustrative_roc.svg',body,f'{name} — ROC Illustration','SYNTHETIC CURVE SHAPE — NOT A PAPER ROC OR MEASURED ROC')

def build_diagnostics():
    from data.paper_reference_values import MODELS, VAD
    for model,m in MODELS.items():
        confusion_matrix(model,m['accuracy'])
        roc_curve(model,VAD['Average'][5]/100)
