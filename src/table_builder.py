import csv
from config import TABLES
from data.paper_reference_values import MODELS,VAD,METRIC_NAMES,WINDOW_ACCURACY
from src.image_utils import canvas,save,footer,get_font,NAVY,BLUE,GRID,TEXT,MUTED
from PIL import ImageDraw

def write_csv(path,headers,rows):
    with open(path,'w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f); w.writerow(headers); w.writerows(rows)

def table_png(filename,title,headers,rows,widths=None):
    widths=widths or [max(170,1050//len(headers))]*len(headers); row_h=48; height=190+(len(rows)+1)*row_h
    im,d=canvas(title,'',1200,height); x0=65; y=145
    x=x0
    for i,h in enumerate(headers):
        d.rectangle((x,y,x+widths[i],y+row_h),fill=NAVY); d.text((x+10,y+row_h/2),str(h),font=get_font(13,True),fill='white',anchor='lm'); x+=widths[i]
    y+=row_h
    for ri,row in enumerate(rows):
        x=x0; bg=(246,249,252) if ri%2==0 else 'white'
        for i,val in enumerate(row):
            d.rectangle((x,y,x+widths[i],y+row_h),fill=bg,outline=GRID,width=1)
            txt=str(val); d.text((x+10,y+row_h/2),txt[:30],font=get_font(12),fill=TEXT,anchor='lm'); x+=widths[i]
        y+=row_h
    footer(d,1200,height,'')
    save(im,TABLES/filename)

def build_tables():
    model_rows=[[n,f'{m["accuracy"]:.2f}',' '] for n,m in MODELS.items()]
    vad_rows=[[d]+[f'{v:.1f}' for v in vals]+[' '] for d,vals in VAD.items()]
    window_rows=[[n,f'{v:.1f}',' '] for n,v in WINDOW_ACCURACY.items()]
    write_csv(TABLES/'01_model_accuracy.csv',['Model','Accuracy (%)',' '],model_rows)
    write_csv(TABLES/'02_vad_metrics.csv',['Dimension']+METRIC_NAMES+[' '],vad_rows)
    write_csv(TABLES/'03_signal_window_accuracy.csv',['Signal window','Accuracy (%)',' '],window_rows)
    master=[]
    for n,m in MODELS.items(): master.append([n,'Accuracy',f'{m["accuracy"]:.2f}',' '])
    for dim,vals in VAD.items():
        for metric,val in zip(METRIC_NAMES,vals): master.append([dim,metric,f'{val:.1f}',' '])
    write_csv(TABLES/'04_master_results.csv',['Model / Dimension','Metric','Value (%)',' '],master)
    table_png('01_model_accuracy_table.png','Model Accuracy Summary',['Model','Accuracy (%)',' '],model_rows,[500,230,300])
    table_png('02_vad_metrics_table.png','VAD Performance Summary',['Dimension']+METRIC_NAMES+[' '],vad_rows,[180,130,130,130,130,130,100,180])
    table_png('03_signal_window_table.png','Signal Window Accuracy',['Window','Accuracy (%)',' '],window_rows,[400,300,300])
    table_png('04_master_results_table.png','Master Performance Results',['Model / Dimension','Metric','Value (%)',' '],master,[350,260,200,250])
