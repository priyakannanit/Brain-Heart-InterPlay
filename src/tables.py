import csv
from config import TABLES
from data.metrics import MODELS, VAD_ACCURACY, OVERALL_METRICS
from src.graphics import canvas, save, font, NAVY, GRID, TEXT, LIGHT

def write_csv(path, headers, rows):
    with open(path,"w",newline="",encoding="utf-8-sig") as f:
        writer=csv.writer(f); writer.writerow(headers); writer.writerows(rows)

def draw_table(filename,title,headers,rows,widths):
    row_h=48; height=150+(len(rows)+1)*row_h
    im,d=canvas(title,1200,height); x0,y=55,115
    x=x0
    for i,h in enumerate(headers):
        d.rectangle((x,y,x+widths[i],y+row_h),fill=NAVY)
        d.text((x+10,y+row_h//2),str(h),fill="white",font=font(14,True),anchor="lm"); x+=widths[i]
    y+=row_h
    for ri,row in enumerate(rows):
        x=x0; bg=LIGHT if ri%2==0 else "white"
        for i,value in enumerate(row):
            d.rectangle((x,y,x+widths[i],y+row_h),fill=bg,outline=GRID,width=1)
            d.text((x+10,y+row_h//2),str(value),fill=TEXT,font=font(13),anchor="lm"); x+=widths[i]
        y+=row_h
    save(im,TABLES/filename)

def build_tables():
    model=[[name,f"{v['accuracy']:.2f}"] for name,v in MODELS.items()]
    vad=[[name,f"{v:.1f}"] for name,v in VAD_ACCURACY.items()]
    overall=[[name,f"{v:.1f}"] for name,v in OVERALL_METRICS.items()]
    master=[["Model",name,f"{v['accuracy']:.2f}"] for name,v in MODELS.items()]
    master += [["VAD",name,f"{v:.1f}"] for name,v in VAD_ACCURACY.items()]
    master += [["Overall",name,f"{v:.1f}"] for name,v in OVERALL_METRICS.items()]
    sets=[("01_model_accuracy",["Model","Accuracy (%)"],model,"Model Accuracy Comparison"),
          ("02_vad_accuracy",["Dimension","Accuracy (%)"],vad,"VAD Accuracy Summary"),
          ("03_overall_metrics",["Metric","Value (%)"],overall,"Overall Performance Metrics"),
          ("04_master_results",["Category","Measure","Value (%)"],master,"Overall Results")]
    for stem,headers,rows,title in sets:
        write_csv(TABLES/(stem+".csv"),headers,rows)
        draw_table(stem+"_table.png",title,headers,rows,[300,420,250] if len(headers)==3 else [650,420])
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment
        wb=Workbook(); ws=wb.active; ws.title="Performance Summary"
        ws.append(["Category","Measure","Value (%)"])
        for row in master: ws.append(row)
        for cell in ws[1]:
            cell.font=Font(bold=True,color="FFFFFF"); cell.fill=PatternFill("solid",fgColor="1A3759")
            cell.alignment=Alignment(horizontal="center")
        ws.column_dimensions["A"].width=18; ws.column_dimensions["B"].width=30; ws.column_dimensions["C"].width=16
        wb.save(TABLES/"05_performance_summary.xlsx")
    except ImportError:
        pass
