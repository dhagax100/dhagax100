import copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.opc.packuri import PackURI
F="MSc Defense - Nuradin Abdukadir Ahmed.pptx"
p=Presentation(F); lst=p.slides._sldIdLst
def title(s):
    for sh in s.shapes:
        if sh.has_text_frame and 0.3<sh.top/914400<0.5 and sh.height/914400>0.4: return sh.text_frame.text
def S(t): return [s for s in p.slides if title(s)==t][0]
# ---- 1. conclusions: remove validation, relayout
c=S("Conclusions")
body=[sh for sh in c.shapes if 1.0<sh.top/914400<7.0]
body.sort(key=lambda x:x.top)
val=[sh for sh in body if abs(sh.top/914400-1.15)<0.01]
for sh in val: sh._element.getparent().remove(sh._element)
body=[sh for sh in body if sh not in val]
rows={}
for sh in body: rows.setdefault(round(sh.top/914400,2),[]).append(sh)
ys=sorted(rows)
y=1.15
for k,yy in enumerate(ys):
    last=(k==len(ys)-1)
    h=1.55 if last else 0.7
    if last: y+=0.05
    for sh in rows[yy]: sh.top=Inches(y); sh.height=Inches(h)
    y+=h+0.1
print("conclusion rows",len(ys))
# ---- 2. acknowledgments
a=S("Acknowledgments")
tb=[sh for sh in a.shapes if sh.has_text_frame and sh.text_frame.text.startswith("\u25aa  Dr. Hussein")][0]
tf=tb.text_frame
last=tf.paragraphs[-1]
for txt in ("The KFUPM community, for a supportive academic home","The Somali community at KFUPM, for their support throughout my studies"):
    newp=copy.deepcopy(last._p); last._p.addnext(newp)
    from pptx.text.text import _Paragraph
    para=_Paragraph(newp,last._parent); r=para.runs
    r[0].text="\u25aa  "+txt
    for x in r[1:]: x.text=""
    last=para
# ---- 3. Bellos disambiguation
for s in p.slides:
    for sh in s.shapes:
        if sh.has_text_frame:
            for para in sh.text_frame.paragraphs:
                for r in para.runs:
                    if "Bellos 2017" in r.text and "Bellos 2017a" not in r.text and "Bellos 2017b" not in r.text:
                        t=title(s)
                        r.text=r.text.replace("Bellos 2017","Bellos 2017a" if t=="Performance Parameters" else "Bellos 2017b")
te=S("Thermal Efficiency")
for sh in te.shapes:
    if sh.shape_type==13 and abs(sh.left/914400-7.25)<0.05:
        te.part.related_part(sh._element.blipFill.blip.rEmbed)._blob=open("_work/extra/te_lit.png","rb").read()
# ---- 4. references slides
REFS=[
"Ahmed and Natarajan (2019). Thermal performance enhancement in a parabolic trough receiver tube with internal toroidal rings: A numerical investigation. Applied Thermal Engineering, 162, 114224.",
"ANSYS Inc. (2019). ANSYS Fluent Theory Guide, Release 19.5. ANSYS Inc.",
"Basbous, N., Taqi, M., and Janan, M. A. (2016). Thermal performances analysis of a parabolic trough solar collector using different nanofluids. IRSEC 2016, Marrakech.",
"Bejan, A. (1996). Entropy Generation Minimization. CRC Press.",
"Bellos, E., Tzivanidis, C., Antonopoulos, K. A., and Gkinis, G. (2016). Thermal enhancement of solar parabolic trough collectors by using nanofluids and converging-diverging absorber tube. Renewable Energy, 94, 213-222.",
"Bellos, E., Tzivanidis, C., and Antonopoulos, K. A. (2017a). A detailed working fluid investigation for solar parabolic trough collectors. Applied Thermal Engineering, 114, 374-386.",
"Bellos, E., Tzivanidis, C., and Tsimpoukis, D. (2017b). Multi-criteria evaluation of parabolic trough collector with internally finned absorbers. Applied Energy, 205, 540-561.",
"Bellos, E., and Tzivanidis, C. (2018). Thermal analysis of parabolic trough collector operating with mono and hybrid nanofluids. Sustainable Energy Technologies and Assessments, 26, 105-115.",
"Benabderrahmane, A., Aminallah, M., Laouedj, S., Benazza, A., and Solano, J. P. (2016). Heat transfer enhancement in a parabolic trough solar receiver using longitudinal fins and nanofluids. Journal of Thermal Science, 25(5), 410-417.",
"Cabrera, F. J., Fernandez-Garcia, A., Silva, R. M. P., and Perez-Garcia, M. (2013). Use of parabolic trough solar collectors for solar refrigeration and air-conditioning applications. Renewable and Sustainable Energy Reviews, 20, 103-118.",
"Dow (2012). SYLTHERM 800 Heat Transfer Fluid: Product Technical Data. Dow Chemical Company.",
"Dupeyrat, P., Menezo, C., and Fortuin, S. (2014). Study of the thermal and electrical performances of PVT solar hot water system. Energy and Buildings, 68, 751-755.",
"International Energy Agency (2010). Technology Roadmap: Concentrating Solar Power. Paris: IEA.",
"Incropera, F. P., and DeWitt, D. P. (2006). Introduction to Heat Transfer (5th ed.). John Wiley and Sons.",
"International Renewable Energy Agency (2015). Renewable Power Generation Costs in 2014. Abu Dhabi: IRENA.",
"Jaramillo, O. A., Borunda, M., Velazquez-Lucho, K. M., and Robles, M. (2016). Parabolic trough solar collector for low enthalpy processes: An analysis of the efficiency enhancement by using twisted tape inserts. Renewable Energy, 93, 125-141.",
"Kalogirou, S. A. (2004). Solar thermal collectors and applications. Progress in Energy and Combustion Science, 30(3), 231-295.",
"Khan, M. S., Yan, M., Ali, H. M., Amber, K. P., Bashir, M. A., Akbar, B., and Javed, S. (2020). Comparative performance assessment of different absorber tube geometries for parabolic trough solar collector using nanofluid. Journal of Thermal Analysis and Calorimetry, 142, 2227-2241.",
"Kim, H., Chinnasamy, V., Ham, J., and Cho, H. (2025). Parabolic trough collectors: A comprehensive review of design innovations, optimization studies and applications. Energy Conversion and Management, 327, 119534.",
"Lewis, N. S., and Nocera, D. G. (2006). Powering the planet: Chemical challenges in solar energy utilization. Proceedings of the National Academy of Sciences, 103(43), 15729-15735.",
"Li, X., Xu, E., Ma, L., Song, S., and Xu, L. (2019). Modeling and dynamic simulation of a steam generation system for a parabolic trough solar power plant. Renewable Energy, 132, 998-1017.",
"Mwesigye, A., Bello-Ochende, T., and Meyer, J. P. (2013). Numerical investigation of entropy generation in a parabolic trough receiver at different concentration ratios. Energy, 53, 114-127.",
"Mwesigye, A., Bello-Ochende, T., and Meyer, J. P. (2014). Heat transfer and thermodynamic performance of a parabolic trough receiver with centrally placed perforated plate inserts. Applied Energy, 136, 989-1003.",
"Mwesigye, A., Bello-Ochende, T., and Meyer, J. P. (2016a). Heat transfer and entropy generation in a parabolic trough receiver with wall-detached twisted tape inserts. International Journal of Thermal Sciences, 99, 238-257.",
"Mwesigye, A., Huan, Z., and Meyer, J. P. (2016b). Thermal performance and entropy generation analysis of a high concentration ratio parabolic trough solar collector with Cu-Therminol VP-1 nanofluid. Energy Conversion and Management, 120, 449-465.",
"Nazir, M. S., Shahsavar, A., Afrand, M., Arici, M., Nizetic, S., Ma, Z., and Oztop, H. F. (2021). A comprehensive review of parabolic trough solar collectors equipped with turbulators and numerical evaluation of hydrothermal performance of a novel model. Sustainable Energy Technologies and Assessments, 45, 101103.",
"Olia, H., Torabi, M., Bahiraei, M., Ahmadi, M. H., Goodarzi, M., and Safaei, M. R. (2019). Application of nanofluids in thermal performance enhancement of parabolic trough solar collector: State-of-the-art. Applied Sciences, 9(3), 463.",
"Petela, R. (1964). Exergy of heat radiation. Journal of Heat Transfer, 86(2), 187-192.",
"Shih, T.-H., Liou, W. W., Shabbir, A., Yang, Z., and Zhu, J. (1995). A new k-epsilon eddy viscosity model for high Reynolds number turbulent flows. Computers and Fluids, 24(3), 227-238.",
"Timofeeva, E. V., Routbort, J. L., and Singh, D. (2009). Particle shape effects on thermophysical properties of alumina nanofluids. Journal of Applied Physics, 106, 014304.",
"Webb, R. L. (1981). Performance evaluation criteria for use of enhanced heat transfer surfaces in heat exchanger design. International Journal of Heat and Mass Transfer, 24(4), 715-726.",
"Zhu, X., Zhu, L., and Zhao, J. (2017). Wavy-tape insert designed for managing highly concentrated solar energy on absorber tube of parabolic trough receiver. Energy, 141, 1146-1155."]
print(len(REFS))
src=S("Recommendations for Future Work")
def newslide(tt):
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
            r=sh.text_frame.paragraphs[0].runs; r[0].text=tt
            for x in r[1:]: x.text=""
    return ns
half=16
for k,(chunk,tt) in enumerate(((REFS[:half],"References (1 of 2)"),(REFS[half:],"References (2 of 2)"))):
    ns=newslide(tt)
    for col in (0,1):
        part=chunk[col*8:(col+1)*8]
        tb=ns.shapes.add_textbox(Inches(0.4+col*6.35),Inches(1.1),Inches(6.15),Inches(5.9)); tf=tb.text_frame; tf.word_wrap=True
        for j,t in enumerate(part):
            para=tf.paragraphs[0] if j==0 else tf.add_paragraph(); para.space_after=Pt(5)
            r=para.add_run(); r.text=t; r.font.size=Pt(12); r.font.name="Times New Roman"; r.font.color.rgb=RGBColor(0x1a,0x1a,0x1a)
# order: refs between recommendations and acknowledgments
ids=list(lst); r1,r2=ids[-2],ids[-1]
lst.remove(r1); lst.remove(r2)
ai=[i for i,s in enumerate(p.slides) if title(s)=="Acknowledgments"][0]
lst.insert(ai,r1); lst.insert(ai+1,r2)
N=len(p.slides)
for i,s in enumerate(p.slides,1):
    s.part.partname=PackURI(f'/ppt/slides/slide{i}.xml')
    for sh in s.shapes:
        if sh.has_text_frame and sh.left/914400>12 and sh.top/914400>7 and "/" in sh.text_frame.text:
            rr=sh.text_frame.paragraphs[0].runs; rr[0].text=f"{i} / {N}"
            for x in rr[1:]: x.text=""
p.save(F); print(N)
