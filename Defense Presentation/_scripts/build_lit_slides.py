import copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
F="MSc Defense - Nuradin Abdukadir Ahmed.pptx"
p=Presentation(F)
NAVY=RGBColor(0x1f,0x38,0x64); RED=RGBColor(0xa3,0x1b,0x1b); GREEN=RGBColor(0x0e,0x7a,0x55); DARK=RGBColor(0x1a,0x1a,0x1a)
# 1. remove slide 9 (Two Levers)
lst=p.slides._sldIdLst; ids=list(lst)
tgt=None
for sid in ids:
    s=p.slides.get(int(sid.get('id'))) if hasattr(p.slides,'get') else None
for i,s in enumerate(p.slides):
    t=[sh.text_frame.text for sh in s.shapes if sh.has_text_frame]
    if "Two Levers to Remove Heat Faster" in t: idx=i
sid=ids[idx]; p.part.drop_rel(sid.rId); lst.remove(sid)
# find slides
def find(title):
    for s in p.slides:
        for sh in s.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip()==title: return s
src=[s for s in p.slides if any(sh.has_text_frame and sh.text_frame.text.startswith("Passive inserts") for sh in s.shapes)][0]
def make(title,cards,take,figs):
    s=p.slides.add_slide(src.slide_layout)
    for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
    for sh in src.shapes:
        if sh.top/914400<0.95 or sh.top/914400>7.0:
            el=copy.deepcopy(sh._element); s.shapes._spTree.append(el)
            if sh.shape_type==13:
                rid=sh._element.blipFill.blip.rEmbed
                img=src.part.related_part(rid)
                new=s.part.relate_to(img,"http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
                el.blipFill.blip.rEmbed=new
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip()=="Passive inserts": pass
    # title text
    for sh in s.shapes:
        if sh.has_text_frame and sh.top/914400<0.5 and sh.top/914400>0.3 and sh.height/914400>0.4:
            r=sh.text_frame.paragraphs[0].runs; r[0].text=title
            for x in r[1:]: x.text=""
    X0,GAP,CW=0.5,0.17,4.0
    for k,(head,study,lines,col) in enumerate(cards):
        x=X0+k*(CW+GAP)
        box=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(1.15),Inches(CW),Inches(5.05))
        box.fill.solid(); box.fill.fore_color.rgb=RGBColor(0xf4,0xf7,0xfb); box.line.color.rgb=col; box.line.width=Pt(1.5); box.shadow.inherit=False
        hd=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(1.15),Inches(CW),Inches(0.5))
        hd.fill.solid(); hd.fill.fore_color.rgb=col; hd.line.color.rgb=col; hd.shadow.inherit=False
        tf=hd.text_frame; tf.vertical_anchor=MSO_ANCHOR.MIDDLE; pa=tf.paragraphs[0]; pa.alignment=PP_ALIGN.CENTER
        r=pa.add_run(); r.text=head; r.font.size=Pt(16); r.font.bold=True; r.font.name="Times New Roman"; r.font.color.rgb=RGBColor(255,255,255)
        s.shapes.add_picture(figs[k],Inches(x+0.1),Inches(1.72),Inches(3.8),Inches(2.2))
        tb=s.shapes.add_textbox(Inches(x+0.1),Inches(3.97),Inches(CW-0.2),Inches(0.6)); tf=tb.text_frame; tf.word_wrap=True
        r=tf.paragraphs[0].add_run(); r.text=study; r.font.size=Pt(13); r.font.bold=True; r.font.name="Times New Roman"; r.font.color.rgb=col
        tb=s.shapes.add_textbox(Inches(x+0.1),Inches(4.6),Inches(CW-0.2),Inches(1.55)); tf=tb.text_frame; tf.word_wrap=True
        for j,l in enumerate(lines):
            pa=tf.paragraphs[0] if j==0 else tf.add_paragraph()
            r=pa.add_run(); r.text="▪  "+l; r.font.size=Pt(14); r.font.name="Times New Roman"; r.font.color.rgb=DARK
            pa.space_after=Pt(3)
    bar=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.5),Inches(6.3),Inches(12.33),Inches(0.7))
    bar.fill.solid(); bar.fill.fore_color.rgb=RGBColor(0xdc,0xe6,0xf2); bar.line.fill.background(); bar.shadow.inherit=False
    tf=bar.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE; pa=tf.paragraphs[0]; pa.alignment=PP_ALIGN.CENTER
    r=pa.add_run(); r.text=take; r.font.size=Pt(15); r.font.bold=True; r.font.name="Times New Roman"; r.font.color.rgb=NAVY
    return s
L="_work/lit/"
passive=make("Literature: Passive Inserts Alone",[
 ("Wall-detached twisted tape","Mwesigye 2016a: thermal oil, Re 1.0×10⁴ to 1.4×10⁶",
  ["Thermal enhancement factor 4-68 %","Thermal efficiency up 5-10 % at lower flow rates and selected twist ratios","Part of the flow passes between tape and wall, so the blockage is lower"],NAVY),
 ("Central perforated plate","Mwesigye 2014: Syltherm 800, Re 1.0×10⁴ to 7.4×10⁵",
  ["Nusselt number ratio about 7.12","Friction factor ratio about 12.75","PEC about 3.05 (values compiled by Nazir 2021)"],NAVY),
 ("Wavy tape","Zhu 2017: Syltherm 800, Re 7.2×10⁴ to 2.2×10⁵",
  ["Nusselt number ratio about 4.17","PEC about 2.44 (values compiled by Nazir 2021)","Added flow resistance; performance depends on the geometry"],NAVY)],
 "Stronger mixing lifts Nusselt number, but friction rises with it, so PEC is the fair measure",
 [L+"p1.png",L+"p2.png",L+"p3.png"])
nano=make("Literature: Nanofluids Alone",[
 ("Cu in Therminol VP-1","Mwesigye 2016b: 6 vol.%, 400 K, Re about 650,000",
  ["Heat transfer coefficient up to +32 %","Thermal efficiency up to +12.5 %; entropy generation down about 30 %","Pressure drop rises from about 3,000 to 7,734 Pa/m"],GREEN),
 ("Metals and oxides in Syltherm 800","Basbous 2016: 5 vol.% of each nanoparticle",
  ["Heat transfer coefficient: Ag +36 %, Cu +33 %, CuO +27 %, Al₂O₃ +18 %","Heat loss reduced by about 21 %","Material choice matters, not only conductivity"],GREEN),
 ("Hybrid Al₂O₃-TiO₂ in oil","Bellos and Tzivanidis 2018: mono against hybrid nanofluids",
  ["Thermal efficiency up about 1.8 %, mainly through a higher Nusselt number","Properties can be tuned by choosing complementary particles","Stability, viscosity and cost are harder to control"],GREEN)],
 "Nanofluids raise heat transfer, but a higher viscosity raises pumping power",
 [L+"n1.png",L+"n2.png",L+"n3.png"])
comb=make("Literature: Passive Inserts with Nanofluids",[
 ("Converging-diverging tube","Bellos 2016: Al₂O₃ in thermal oil",
  ["Thermal efficiency up 4.25 % with the nanofluid","Pressurized water gave 6.34 %","Mean gain over the plain tube about 4.55 %"],RED),
 ("Twisted tape or fins","Khan 2020: Al₂O₃/water, three absorber geometries",
  ["Twisted tape 72.26 %, internal fins 72.10 %, smooth tube 71.09 % thermal efficiency","Heat transfer coefficient up to 118 % higher","The margin between geometries is small"],RED),
 ("Longitudinal fins","Benabderrahmane 2016: fins with different nanofluids",
  ["Thermal enhancement 1.3 to 1.8 times","Cu and SiC particles beat carbon and Al₂O₃","Nanoparticle material changes the result, not only the geometry"],RED)],
 "The combination beats either route alone, but the gain depends on the pairing and the pressure drop must be tracked",
 [L+"c1.png",L+"c2.png",L+"c3.png"])
# reorder: overview, passive, Nazir table, nano, combined
sl=p.slides._sldIdLst; items=list(sl)
def pos(s): return [x for x in items if p.slides.get(int(x.get('id'))) is s] if False else None
ids={}
for x,s in zip(list(sl),p.slides): ids[id(s)]=x
over=src; nazir=[s for s in p.slides if any(sh.has_text_frame and sh.text_frame.text.startswith("Average values compiled by Nazir") for sh in s.shapes)][0]
for s in (passive,nano,comb): sl.remove(ids[id(s)])
i_over=list(sl).index(ids[id(over)]); sl.insert(i_over+1,ids[id(passive)])
i_n=list(sl).index(ids[id(nazir)]); sl.insert(i_n+1,ids[id(nano)]); sl.insert(i_n+2,ids[id(comb)])
# renumber footers
N=len(p.slides)
for i,s in enumerate(p.slides,1):
    for sh in s.shapes:
        if sh.has_text_frame and sh.left/914400>12 and sh.top/914400>7 and "/" in sh.text_frame.text:
            r=sh.text_frame.paragraphs[0].runs; r[0].text=f"{i} / {N}"
            for x in r[1:]: x.text=""
from pptx.opc.packuri import PackURI
for i,s in enumerate(p.slides,1): s.part.partname=PackURI(f'/ppt/slides/slide{i}.xml')
p.save(F); print(N)
