"""Generate vector poster and standalone figures. Coordinates use a top-left origin."""
import os
from pathlib import Path
import pypdfium2 as pdf
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

os.chdir(Path(__file__).resolve().parent)
fonts = Path(os.getenv("POSTER_FONTS", "/System/Library/Fonts/Supplemental"))
for name, file in [('R','Arial'), ('B','Arial Bold'), ('S','Georgia Bold')]:
    pdfmetrics.registerFont(TTFont(name, str(fonts / (file+'.ttf'))))

ink, muted, green, blue, gold = '#102F36','#405E64','#006857','#24599C','#985009'
mint, sky, sand, pale, white = '#DFF3E9','#E4EFFB','#FFF0D8','#EFF4F3','#FFFFFF'
def box(x,y,w,h,col,r=0):
    c.setFillColor(HexColor(col))
    c.roundRect(x,-y-h,w,h,r,fill=1,stroke=0)

def label(x,y,s,size=20,font='R',col=ink,width=None):
    if width and pdfmetrics.stringWidth(s,font,size)>width:
        raise ValueError((s,pdfmetrics.stringWidth(s,font,size),width))
    c.setFillColor(HexColor(col))
    c.setFont(font,size)
    c.drawString(x,-y,s)

def path(points,col=muted,arrow=False,dash=False):
    c.setStrokeColor(HexColor(col))
    c.setLineWidth(2.4)
    c.setDash([7,5] if dash else [])
    p=c.beginPath()
    p.moveTo(points[0][0],-points[0][1])
    for x,y in points[1:]:
        p.lineTo(x,-y)
    c.drawPath(p)
    if arrow:
        c.setDash([])
        c.line(x-8,-y+5,x,-y)
        c.line(x-8,-y-5,x,-y)

def tile(name,x,y,n):
    c.drawImage('../manuscript/figures/assets/evaluated_public_'+name+'.png',x,-y-n,n,n)

def pipeline():
    for x,t in [(0,'01    INPUT'),(206,'02    PREVIEW'),(452,'03    ERROR MODELS'),(741,'04    BATCH BUDGET'),(1024,'05    ACTION')]:
        label(x,24,t,17,'B',green)
    for x,w in [(0,172),(206,212),(452,255),(741,228)]:
        box(x,66,w,190,pale,9)
        path([(x+w,161),(x+w+29,161)],arrow=True)
    tile('input',20,80,132)
    label(17,240,'Native RGB',22,'B')
    tile('preview',16+206,83,84)
    tile('fast',318,83,84)
    label(222,197,'128 × 128 RGB',21,'B')
    label(222,224,'Threshold mask',20)
    label(222,246,'Mask fraction',19)
    label(468,98,'9 diagnostics',23,'B')
    label(468,124,'Two ridge regressors',19)
    for y,t in [(140,'Preview error'),(194,'Refinement error')]:
        box(466,y,227,44,white,5)
        label(478,y+29,t,21,'B',blue)
    label(757,100,'Minimize total',22,'B')
    label(757,126,'predicted cost',22,'B')
    label(757,169,'Return Q outputs',21)
    label(757,198,'Refine at most K',21)
    label(757,235,'Q = 30, K = 10',20,'B',green)
    for y,col,bg,title,sub,im in [(43,green,mint,'Accept   /   20','Return preview area','fast'),(136,blue,sky,'Refine   /   10','Run RF at full size','rf'),(229,gold,sand,'Defer   /   10','Withhold the estimate',None)]:
        box(1024,y,336,84,bg,8)
        label(1040,y+33,title,24,'B',col)
        label(1040,y+62,sub,20)
        if im: tile(im,1278,y+8,68)
        path([(998,161),(998,y+42),(1020,y+42)],arrow=True)
    path([(86,256),(86,292),(983,292),(983,178),(1020,178)],blue,True,True)
    box(194,271,672,41,white)
    label(200,299,'Only Refine runs the 32-tree random forest (RF) on native RGB',20,'B',blue,664)
    box(0,332,1360,65,ink,8)
    label(19,373,'EVALUATION',18,'B','#92E2C4')
    label(169,374,'Score both estimates on the same 30 images',23,'B',white)
    label(702,374,'Router vs. development median   •   Check foreground retained',20,'R',white)

def evidence():
    label(0,32,'Does routing beat a constant?',30,'S')
    label(0,65,'Mean absolute error on returned images, in percentage points (lower is better)',20,'R',muted)
    for x,title in [(0,'40 images  /  held-out RF'),(402,'227 images  /  five-fold RF')]:
        label(x,112,title,22,'B')
    for j,(name,col,vals) in enumerate([('Random',muted,[7.33,6.01]),('Router',blue,[3.74,4.44]),('Median',green,[3.52,3.52])]):
        for x,val in zip([0,402],vals):
            y=134+j*43
            label(x,y+20,name,20,'B',col)
            box(x+94,y,28*val,23,col,3)
            label(x+104+28*val,y+20,f'{val:.2f}',20,'B',col)
    label(0,289,'Random uses the median of 1,000 assignments on the held-out split',19)
    label(0,314,'and one fixed seed across folds. Each median prior uses the router’s cases.',19)
    path([(801,8),(801,319)],'#CDDBD8')
    label(834,32,'What gets left out?',30,'S')
    label(834,65,'Pooled RF across five folds  /  133 parent groups',20,'R',muted)
    for y,t,v,col in [(102,'Images returned',75.33,blue),(183,'Annotated foreground retained',58.34,green)]:
        label(834,y+13,t,21,'B')
        label(1260,y+13,f'{v:.2f}%',23,'B',col)
        box(834,y+26,521,24,'#DFE7E6',3)
        box(834,y+26,521*v/100,24,col,3)
    label(834,289,'The 56 deferred images contain 41.66% of the',20)
    label(834,314,'annotated whole-boll area across all 227 images.',20)

def poster():
    box(0,0,1440,190,ink)
    label(40,34,'AgriAI 2027    /    SECOND INTERNATIONAL WORKSHOP ON AI IN AGRICULTURE    •    AAAI 2027',18,'B','#9DE8CC')
    label(40,87,'Accept, Refine, or Defer:',50,'S',white)
    label(40,128,'Rethinking Accuracy and Coverage in AI-Based Cotton Phenotyping',34,'B',white)
    label(40,166,'Harshitha Manjunatha¹   ·   Prabha Sundaravadivel²*   ·   Prajwal Mahesha Sethurani¹   ·   Lakshman Tamil¹   ·   H. Allen Torbert³',21,'R',white,1360)
    label(40,219,'¹ The University of Texas at Dallas      ² The University of Texas at Tyler      ³ National Soil Dynamics Lab, USDA-ARS      * Corresponding author',18,'R',muted,1360)
    label(40,270,'Across five folds, a constant beat the router on the same images.',32,'S',green,1360)
    label(40,308,'We estimate the fraction of each image covered by whole bolls, including shells. The diagram shows the 40-image test split.',22,'R',ink,1360)
    c.saveState()
    c.translate(40,-332)
    pipeline()
    c.restoreState()
    c.saveState()
    c.translate(40,-759)
    evidence()
    c.restoreState()
    box(0,1107,1440,93,mint)
    label(40,1144,'The median reduced pooled RF error by 0.92 pp (paired 95% interval 0.15–1.86). One fold drove most of the gap.',23,'B',green,1360)
    label(40,1178,'The held-out difference was inconclusive. The five-fold analysis was post hoc and used the same proximal dataset. UAV performance remains untested.',18,'R',ink,1360)
    label(40,1237,'Images adapted from Adke et al. (2022)  •  CC BY 4.0  •  doi.org/10.6084/m9.figshare.19665096.v1',17,'R',muted)
    label(1050,1237,'github.com/harshitha-8/aai_2027',19,'B',green)

for name,draw,w,h,scale in [('pipeline',pipeline,1360,400,1),('evidence',evidence,1360,334,1),('poster',poster,1440,1260,2.4)]:
    c=Canvas(name+'.pdf',pagesize=(w*scale,h*scale),invariant=True)
    c.setTitle('Accept, Refine, or Defer? | '+name.capitalize())
    c.setAuthor('Manjunatha et al.')
    c.translate(0,h*scale)
    c.scale(scale,scale)
    draw()
    c.save()
    with pdf.PdfDocument(name+'.pdf') as doc:
        doc[0].render(scale=2/scale).to_pil().save(name+'.png')
