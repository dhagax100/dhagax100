import copy, io
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.opc.packuri import PackURI
S="/tmp/claude-0/-home-user-dhagax100/1721b0cc-67bb-5910-9b81-140c886e3b96/scratchpad/"
p=Presentation(S+"base.pptx"); old=Presentation(S+"old.pptx"); lst=p.slides._sldIdLst
def title(s):
    for sh in s.shapes:
        if sh.has_text_frame and 0.3<sh.top/914400<0.5 and sh.height/914400>0.4: return sh.text_frame.text
def settitle(s,t):
    for sh in s.shapes:
        if sh.has_text_frame and 0.3<sh.top/914400<0.5 and sh.height/914400>0.4:
            r=sh.text_frame.paragraphs[0].runs; r[0].text=t
            for x in r[1:]: x.text=""
# 1. delete heat-loss slide
ids=list(lst)
for i,s in enumerate(list(p.slides)):
    if title(s)=="Model Validation: Heat-Loss Trend":
        p.part.drop_rel(ids[i].rId); lst.remove(ids[i]); break
def S_(t): return [s for s in p.slides if title(s)==t][0]
therm=S_("Thermal Efficiency"); exg=S_("Exergetic Efficiency")
def clone_chrome(src):
    ns=p.slides.add_slide(src.slide_layout)
    for sh in list(ns.shapes): sh._element.getparent().remove(sh._element)
    for sh in src.shapes:
        if sh.top/914400<0.95 or sh.top/914400>7.0:
            el=copy.deepcopy(sh._element); ns.shapes._spTree.append(el)
            if sh.shape_type==13:
                new=ns.part.relate_to(src.part.related_part(sh._element.blipFill.blip.rEmbed),"http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
                el.blipFill.blip.rEmbed=new
    return ns
oldby={}
for s in old.slides:
    if title(s) in ("Thermal Efficiency","Exergetic Efficiency"): oldby[title(s)]={sh.shape_id:sh for sh in s.shapes}
# 2. new thermal efficiency figure slide
nt=clone_chrome(therm); settitle(nt,"Thermal Efficiency")
nt.shapes.add_picture(S+"old_35_19.png",Inches(0.5),Inches(1.1),Inches(6.73),Inches(5.0))
cap=copy.deepcopy(oldby["Thermal Efficiency"][20]._element); nt.shapes._spTree.append(cap)
box=copy.deepcopy(oldby["Thermal Efficiency"][23]._element); nt.shapes._spTree.append(box)
txt=copy.deepcopy(oldby["Thermal Efficiency"][24]._element); nt.shapes._spTree.append(txt)
# 3. new exergy figure slide
ne=clone_chrome(exg); settitle(ne,"Exergetic Efficiency")
ne.shapes.add_picture(S+"old_36_19.png",Inches(0.51),Inches(1.1),Inches(6.77),Inches(5.4))
for sid in (20,21,22,23):
    ne.shapes._spTree.append(copy.deepcopy(oldby["Exergetic Efficiency"][sid]._element))
# rename comparison slides
settitle(therm,"Thermal Efficiency Gain over the Smooth Tube"); settitle(exg,"Exergetic Efficiency Gain over the Smooth Tube")
# reorder: nt before therm, ne before exg
ids=list(lst); nid_t,nid_e=ids[-2],ids[-1]
lst.remove(nid_t); lst.remove(nid_e)
ti=[i for i,s in enumerate(p.slides) if title(s)=="Thermal Efficiency Gain over the Smooth Tube"][0]
lst.insert(ti,nid_t)
ei=[i for i,s in enumerate(p.slides) if title(s)=="Exergetic Efficiency Gain over the Smooth Tube"][0]
lst.insert(ei,nid_e)
N=len(p.slides)
for i,sl in enumerate(p.slides,1):
    sl.part.partname=PackURI(f'/ppt/slides/slide{i}.xml')
    for sh in sl.shapes:
        if sh.has_text_frame and sh.left/914400>12 and sh.top/914400>7 and "/" in sh.text_frame.text:
            r=sh.text_frame.paragraphs[0].runs; r[0].text=f"{i} / {N}"
            for x in r[1:]: x.text=""
p.save("Nuradin's Presentation.pptx"); print(N)
for i,s in enumerate(p.slides,1): print(i,title(s))
