import copy, io
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.opc.packuri import PackURI
F="MSc Defense - Nuradin Abdukadir Ahmed.pptx"
p=Presentation(F); lst=p.slides._sldIdLst
def title(s):
    for sh in s.shapes:
        if sh.has_text_frame and 0.3<sh.top/914400<0.5 and sh.height/914400>0.4: return sh.text_frame.text
def S(t): return [s for s in p.slides if title(s)==t][0]
NAVY=RGBColor(0x1f,0x38,0x64); DARK=RGBColor(0x1a,0x1a,0x1a); GREY=RGBColor(0x55,0x55,0x55)
def tbox(s,x,y,w,h,text,size=14,bold=False,italic=False,color=DARK,align=None):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True
    for j,t in enumerate(text if isinstance(text,list) else [text]):
        para=tf.paragraphs[0] if j==0 else tf.add_paragraph()
        if align: para.alignment=align
        r=para.add_run(); r.text=t; r.font.size=Pt(size); r.font.bold=bold; r.font.italic=italic; r.font.name="Times New Roman"; r.font.color.rgb=color
        para.space_after=Pt(4)
    return tb
# ---- 1. Sheikholeslami removal
v=S("Model Validation: Heat-Loss and Enhanced-Receiver Trends")
by={sh.shape_id:sh for sh in v.shapes}
for i in (21,22,23,24,25,26): by[i]._element.getparent().remove(by[i]._element)
pic=by[19]; pic.left,pic.top,pic.width,pic.height=Inches(3.2),Inches(1.2),Inches(6.9),Inches(4.9)
cap=by[20]; cap.left,cap.top,cap.width=Inches(3.2),Inches(6.15),Inches(6.9)
cap.text_frame.paragraphs[0].alignment=PP_ALIGN.CENTER
cap.text_frame.paragraphs[0].runs[0].text="Heat-loss trend vs Mwesigye 2013"
# ---- 2. property citations
h=S("Hybrid Nanofluid Property Models")
for sh in h.shapes:
    if sh.shape_id==22: sh.width=Inches(5.5); sh.height=Inches(0.394)
for y,hh in ((1.2,0.42),(1.87,0.6),(2.73,0.42),(3.4,0.394)):
    tbox(h,6.0 if y<3.3 else 6.0,y+hh/2-0.15,1.35,0.3,"Timofeeva 2009",12,italic=True,color=GREY)
for sh in h.shapes:
    if sh.shape_id==25:
        sh.text_frame.paragraphs[0].runs[0].text="Syltherm 800: temperature-dependent polynomial properties (Dow 2012)"
        for r in sh.text_frame.paragraphs[0].runs[1:]: r.text=""
        sh.height=Inches(0.7)
    if sh.shape_id==29:
        for para in sh.text_frame.paragraphs:
            t="".join(r.text for r in para.runs)
            if t.startswith("▪  Mixture rules"): para.runs[-1].text+=" (Timofeeva 2009)"
# ---- 3. mesh slide
m=S("Mesh and Grid Independence")
by={sh.shape_id:sh for sh in m.shapes}
ypic=by[23]; yblob=m.part.related_part(ypic._element.blipFill.blip.rEmbed).blob
ypic._element.getparent().remove(ypic._element); by[26]._element.getparent().remove(by[26]._element)
mp=by[19]; mp.left,mp.top,mp.width,mp.height=Inches(0.35),Inches(1.05),Inches(7.85),Inches(5.78)
cap=by[20]; cap._element.getparent().remove(cap._element)
tb=by[21]; tb.left,tb.top,tb.width=Inches(8.4),Inches(2.55),Inches(4.6)
for r in tb.table.rows: r.height=Inches(0.3)
tbox(m,8.4,1.1,4.6,1.3,["Adopted mesh: 4,392,771 elements, 1,699,142 nodes","Unstructured tetrahedral mesh, with inflation layers at the tube wall and the promoter surfaces"],14,bold=False)
m.shapes[-1].text_frame.paragraphs[0].runs[0].font.bold=True
tbox(m,8.4,4.35,4.6,2.4,["Grid independence: the change in Nu and ΔP between the last two meshes is 0.56 % and 0.53 %","The near-wall cells are checked with y⁺ on the next slide"],14)
# ---- 4. y+ slide
src=m
ns=p.slides.add_slide(src.slide_layout)
for sh in list(ns.shapes): sh._element.getparent().remove(sh._element)
for sh in src.shapes:
    if sh.top/914400<0.95 or sh.top/914400>7.0:
        el=copy.deepcopy(sh._element); ns.shapes._spTree.append(el)
        if sh.shape_type==13:
            new=ns.part.relate_to(src.part.related_part(sh._element.blipFill.blip.rEmbed),"http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
            el.blipFill.blip.rEmbed=new
for sh in ns.shapes:
    if sh.has_text_frame and 0.3<sh.top/914400<0.5 and sh.height/914400>0.4:
        r=sh.text_frame.paragraphs[0].runs; r[0].text="Near-Wall Resolution: y⁺ on the Promoter"
        for x in r[1:]: x.text=""
ns.shapes.add_picture(io.BytesIO(yblob),Inches(0.4),Inches(1.1),Inches(5.9),Inches(5.48))
# equation image
fig=plt.figure(figsize=(6.2,1.2),dpi=300); fig.patch.set_alpha(0)
plt.rcParams["mathtext.fontset"]="stix"; plt.rcParams["font.family"]="serif"; plt.rcParams["font.serif"]=["Liberation Serif"]
fig.text(0.0,0.62,r"$y^{+}=\dfrac{\rho\,u_{\tau}\,y}{\mu}$",fontsize=30,va="center")
fig.text(0.55,0.62,r"$u_{\tau}=\sqrt{\tau_{w}/\rho}$",fontsize=30,va="center")
fig.savefig("_work/extra/yplus_eq.png",transparent=True,bbox_inches=None); plt.close(fig)
ns.shapes.add_picture("_work/extra/yplus_eq.png",Inches(6.7),Inches(1.2),Inches(6.2),Inches(1.2))
tbox(ns,6.7,2.45,6.2,0.3,"ANSYS 2019",12,italic=True,color=GREY)
tbox(ns,6.7,2.95,6.2,3.8,[
 "▪  y is the distance from the wall to the centre of the first cell, uτ the friction velocity and τw the wall shear stress",
 "▪  Enhanced wall treatment resolves the viscous sublayer when y⁺ is near 1",
 "▪  On the promoter wall y⁺ is 0.014-0.074, well below 1",
 "▪  The highest values are at the four corners of the square, where the flow turns around the edge and the local shear is strongest",
 "▪  The near-wall cells are placed correctly"],15)
# order: place after mesh slide
ids=list(lst); new_id=ids[-1]; lst.remove(new_id)
mi=[i for i,s in enumerate(p.slides) if title(s)=="Mesh and Grid Independence"][0]
lst.insert(mi+1,new_id)
N=len(p.slides)
for i,s in enumerate(p.slides,1):
    s.part.partname=PackURI(f'/ppt/slides/slide{i}.xml')
    for sh in s.shapes:
        if sh.has_text_frame and sh.left/914400>12 and sh.top/914400>7 and "/" in sh.text_frame.text:
            r=sh.text_frame.paragraphs[0].runs; r[0].text=f"{i} / {N}"
            for x in r[1:]: x.text=""
p.save(F); print(N)
