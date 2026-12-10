"""Build the English report strictly from completed experiment artifacts."""
import json
from pathlib import Path
from xml.sax.saxutils import escape
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports';OUT.mkdir(exist_ok=True)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Subtitle',fontName='Helvetica',fontSize=12,leading=16,textColor=colors.HexColor('#526273'),spaceAfter=12))
styles.add(ParagraphStyle(name='SmallText',fontName='Helvetica',fontSize=8,leading=11,spaceAfter=6))
styles['BodyText'].fontSize=10;styles['BodyText'].leading=14
story=[]
def p(text,style='BodyText'): story.append(Paragraph(escape(str(text)),styles[style]));story.append(Spacer(1,6))
def h(text): p(text,'Heading1')
def table(headers,rows,widths=None):
    data=[[Paragraph(escape(str(z)),styles['SmallText']) for z in row] for row in [headers]+rows]
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dce8f4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#56738a')),('BOTTOMPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f4f6f8')])]))
    story.append(t);story.append(Spacer(1,10))
def page():story.append(PageBreak())
def avg(group,col='macro_f1'):return f"{group[col].mean():.3f} +/- {group[col].std():.3f}"
def footer(c,d):
    c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#526273'))
    c.drawString(42,25,'Top-k Lazy FCA | Reproducible course experiment');c.drawRightString(553,25,str(d.page))
