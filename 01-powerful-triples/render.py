from pathlib import Path
import re, io, subprocess
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

import logging
logging.getLogger('pypdf').setLevel(logging.ERROR)
body=Path('paper.md').read_text()
body=body.replace("**Identically zero resultant.**","### When the resultant vanishes identically\n")
def header(m):
    level,h=m.groups()
    if level=="#":
        return r'{\sffamily\bfseries\color{navy}\fontsize{23}{26}\selectfont '+h+r'\par}\vspace{4pt}'
    if level=="##":
        br=r'\newpage ' if h[0] in '123567' else ''
        return br+r'\vspace{5pt}{\sffamily\bfseries\color{navy}\fontsize{16}{18}\selectfont '+h+r'\par}\vspace{3pt}'
    br=r'\newpage ' if h.startswith(('When the resultant','Simple zeros')) else ''
    return br+r'\vspace{4pt}{\sffamily\bfseries\color{teal}\fontsize{13}{15}\selectfont '+h+r'\par}\vspace{1pt}'
body=re.sub(r'^(#+) (.*)$',header,body,flags=re.M)
body=re.sub(r'\*\*(.*?)\*\*',lambda m:r'\textbf{'+m[1]+r'}',body)
body=re.sub(r'\[([^\]\n]+)\]\((https:[^)\n]+)\)',lambda m:r'\href{'+m[2]+r'}{'+m[1]+r'}',body)
pre=r"""\documentclass[a4paper,11pt]{article}
\usepackage[margin=24mm,top=23mm,bottom=23mm]{geometry}
\usepackage{amsmath,amssymb,xcolor,hyperref}
\definecolor{navy}{HTML}{162E49}
\definecolor{teal}{HTML}{006D68}
\definecolor{ink}{HTML}{13253A}
\hypersetup{colorlinks=true,urlcolor=teal}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\setlength{\emergencystretch}{1.8em}
\linespread{1.055}
\pagestyle{empty}
\raggedbottom
\begin{document}
\color{ink}
\setlength{\abovedisplayskip}{7pt}
\setlength{\belowdisplayskip}{7pt}
"""
Path('body.tex').write_text(pre+body+"\n\\end{document}\n")
subprocess.run(['tectonic','body.tex'],check=True)
rd=PdfReader('body.pdf')
wr=PdfWriter()
wr.add_metadata({'/Title':'Powerful triples and the fifth root','/Creator':'OpenAI Codex (GPT-6)','/Subject':'Research draft for independent review'})
for i,p in enumerate(rd.pages):
    w,h=map(float,(p.mediabox.width,p.mediabox.height))
    buf=io.BytesIO()
    c=canvas.Canvas(buf,pagesize=(w,h))
    margin=68
    c.setLineWidth(.55)
    c.setStrokeColor(HexColor('#BCD1D1'))
    c.line(margin,h-46,w-margin,h-46)
    c.line(margin,46,w-margin,46)
    c.setFont('Helvetica-Bold',8.4)
    c.setFillColor(HexColor('#006D68'))
    c.drawString(margin,h-36,'NUMBER THEORY     /     POWERFUL TRIPLES')
    c.drawRightString(w-margin,h-36,'RESEARCH DRAFT')
    c.setFillColor(HexColor('#42596D'))
    c.setFont('Helvetica',8.4)
    c.drawString(margin,31,'Revised 18 December 2026     /     For independent review')
    c.setFont('Helvetica-Bold',8.4)
    c.drawRightString(w-margin,31,str(i+1)+'   /   '+str(len(rd.pages)))
    if i == 6:
        left, right, y = margin+13, w-margin-13, 135
        span = right-left
        coord = lambda n: left+span*n/242
        c.setFillColor(HexColor('#162E49'))
        c.setFont('Helvetica-Bold',11.8)
        c.drawString(margin,y+61,"The closest triple exceeds the limit by 82")
        c.setFont('Helvetica',9.4)
        c.drawString(margin,y+44,"Each position shows the difference from the smallest number.")
        c.setStrokeColor(HexColor('#006D68'))
        c.setLineWidth(4.5)
        c.line(left,y,coord(160),y)
        c.setStrokeColor(HexColor('#B05128'))
        c.line(coord(160),y,right,y)
        c.setLineWidth(1)
        c.line(coord(160),y-6,coord(160),y+9)
        c.setFont('Helvetica-Bold',9)
        c.setFillColor(HexColor('#93451E'))
        c.drawCentredString(coord(160),y+14,"Limit 160")
        for pos,label in [(0,'A'),(101,'B'),(242,'C')]:
            c.setFillColor(HexColor('#162E49'))
            c.circle(coord(pos),y,4.7,stroke=0,fill=1)
            c.drawCentredString(coord(pos),y-19,label+"   "+str(pos))
    c.save()
    buf.seek(0)
    p.merge_page(PdfReader(buf).pages[0])
    wr.add_page(p)
with open("Powerful-Triples.pdf","wb") as f:wr.write(f)
rd=PdfReader("Powerful-Triples.pdf")
for i,p in enumerate(rd.pages):
    txt=p.extract_text().split('NUMBER THEORY')[0].strip()
    print(i+1,len(txt),txt[:46].replace('\n',' '),"...",txt[-46:].replace('\n',' '))
print("link count",sum(len(p.get('/Annots',[])) for p in rd.pages))
