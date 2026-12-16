import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle, FancyArrowPatch, Wedge
plt.rcParams["font.family"]="serif"; plt.rcParams["font.serif"]=["Times New Roman","Liberation Serif","DejaVu Serif"]
out=sys.argv[1]
NAVY="#1f3864"; RED="#a31b1b"; GREEN="#0e7a55"; GREY="#8a8f98"
W,H=3.8,2.2
def newfig():
    fig=plt.figure(figsize=(W,H),dpi=300); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off"); return fig,ax
def tube(ax,x0=0.2,x1=3.6,yc=1.1,r=0.75):
    ax.add_patch(Rectangle((x0,yc-r),x1-x0,2*r,fc="#e8f1fa",ec=NAVY,lw=2))
    ax.add_patch(Rectangle((x0,yc+r-0.08),x1-x0,0.08,fc="#7b2d2d",ec="none"))
    ax.add_patch(Rectangle((x0,yc-r),x1-x0,0.08,fc="#7b2d2d",ec="none"))
    ax.add_patch(FancyArrowPatch((x0-0.15,yc),(x0+0.2,yc),arrowstyle="-|>",mutation_scale=14,color=NAVY,lw=2)) if False else None
def flow(ax,y=0.12):
    ax.add_patch(FancyArrowPatch((0.3,y),(1.2,y),arrowstyle="-|>",mutation_scale=14,color=NAVY,lw=2))
    ax.text(1.3,y,"flow",va="center",fontsize=12,color=NAVY)
def save(fig,n): fig.savefig(f"{out}/{n}.png",transparent=False,facecolor="white"); plt.close(fig)
# ---- passive 1: wall-detached twisted tape
fig,ax=newfig(); tube(ax,yc=1.15)
x=np.linspace(0.45,3.35,400); w=0.42*np.abs(np.cos((x-0.45)*2*np.pi/1.0))
ax.fill_between(x,1.15-w,1.15+w,color="#b0b5bd",ec="none",alpha=.9); ax.plot(x,1.15+w,color="#444",lw=1.2); ax.plot(x,1.15-w,color="#444",lw=1.2)
flow(ax,0.1); save(fig,"p1")
# ---- passive 2: central perforated plate
fig,ax=newfig(); tube(ax,yc=1.15)
for xp in (0.9,1.8,2.7):
    ax.add_patch(Rectangle((xp,0.75),0.07,0.8,fc="#b0b5bd",ec="#444",lw=1.2))
    for yh in (0.88,1.15,1.42): ax.add_patch(Circle((xp+0.035,yh),0.045,fc="#e8f1fa",ec="#444",lw=.8))
flow(ax,0.1); save(fig,"p2")
# ---- passive 3: wavy tape
fig,ax=newfig(); tube(ax,yc=1.15)
x=np.linspace(0.45,3.35,400); y=1.15+0.38*np.sin((x-0.45)*2*np.pi/0.95)
ax.plot(x,y,color="#444",lw=6,solid_capstyle="round"); ax.plot(x,y,color="#b0b5bd",lw=3.5,solid_capstyle="round")
flow(ax,0.1); save(fig,"p3")
# ---- nano 1: Cu-VP1 bars
def hbars(names,vals,cols,fname,fmt,xmax,title=None):
    fig=plt.figure(figsize=(W,H),dpi=300); ax=fig.add_axes([0.40,0.14,0.52,0.72 if title else 0.82])
    y=np.arange(len(vals))[::-1]
    ax.barh(y,np.abs(vals),color=cols,height=0.62)
    for yi,v in zip(y,vals): ax.text(abs(v)+xmax*0.02,yi,fmt(v),va="center",fontsize=12,fontweight="bold",color="#222")
    ax.set_yticks(y); ax.set_yticklabels(names,fontsize=12); ax.set_xlim(0,xmax*1.35)
    ax.set_xticks([]); [ax.spines[s].set_visible(False) for s in ("top","right","bottom")]
    if title: fig.text(0.02,0.94,title,fontsize=12,color=NAVY,fontweight="bold",va="center")
    save(fig,fname)
hbars(["Heat transfer coeff.","Thermal efficiency","Entropy generation","Pressure drop"],[32,12.5,30,100],[GREEN,GREEN,GREEN,RED],"n1",
      lambda v:{32:"+32 %",12.5:"+12.5 %",30:"−30 %",100:"> +100 %"}[v],100,"Cu in Therminol VP-1, 6 vol.%")
hbars(["Ag","Cu","CuO","Al₂O₃"],[36,33,27,18],[GREEN]*4,"n2",lambda v:f"+{v} %",36,"Heat transfer gain, 5 vol.%, Syltherm 800")
# ---- nano 3: hybrid schematic
fig,ax=newfig(); tube(ax,yc=1.1,r=0.75)
rng=np.random.default_rng(5)
for _ in range(34):
    c=rng.random()<.5
    ax.add_patch(Circle((0.4+rng.random()*3.0,0.5+rng.random()*1.2),0.055 if c else 0.04,fc="#c0392b" if c else "#2c7bb6",ec="k",lw=.4))
ax.add_patch(Circle((0.5,2.02),0.055,fc="#c0392b",ec="k",lw=.4)); ax.text(0.62,2.02,"Al₂O₃",fontsize=12,va="center")
ax.add_patch(Circle((1.45,2.02),0.045,fc="#2c7bb6",ec="k",lw=.4)); ax.text(1.57,2.02,"TiO₂ in thermal oil",fontsize=12,va="center")
save(fig,"n3")
# ---- combined 1: converging-diverging tube + nanofluid
fig,ax=newfig()
xs=np.linspace(0.2,3.6,400); r=0.62+0.2*np.cos((xs-0.2)*2*np.pi/1.1)*0.5
ax.fill_between(xs,1.15-r,1.15+r,color="#e8f1fa"); ax.plot(xs,1.15+r,color="#7b2d2d",lw=3); ax.plot(xs,1.15-r,color="#7b2d2d",lw=3)
for _ in range(30): 
    px=0.3+rng.random()*3.2; ax.add_patch(Circle((px,1.15+(rng.random()-.5)*1.0),0.04,fc="#c0392b",ec="k",lw=.4))
flow(ax,0.1); save(fig,"c1")
# ---- combined 2: Khan bars
fig=plt.figure(figsize=(W,H),dpi=300); ax=fig.add_axes([0.40,0.14,0.50,0.70])
names=["Smooth tube","Internal fins","Twisted tape"]; vals=[71.09,72.10,72.26]
y=np.arange(3)[::-1]; ax.barh(y,[v-70 for v in vals],color=[GREY,"#5b7fb5",GREEN],height=0.6,left=0)
for yi,v in zip(y,vals): ax.text(v-70+0.03,yi,f"{v:.2f} %",va="center",fontsize=12,fontweight="bold")
ax.set_yticks(y); ax.set_yticklabels(names,fontsize=12); ax.set_xlim(0,3.3); ax.set_xticks([]); [ax.spines[s].set_visible(False) for s in ("top","right","bottom")]
fig.text(0.02,0.94,"Thermal efficiency, Al₂O₃/water",fontsize=12,color=NAVY,fontweight="bold",va="center")
fig.text(0.40,0.03,"bars start at 70 %",fontsize=12,color=GREY); save(fig,"c2")
# ---- combined 3: longitudinal fins cross-section
fig,ax=newfig(); ax.set_aspect("equal")
cx,cy,R=1.9,1.1,0.85
ax.add_patch(Circle((cx,cy),R,fc="#e8f1fa",ec="#7b2d2d",lw=3))
for a in np.deg2rad([0,45,90,135,180,225,270,315]):
    ax.plot([cx+R*np.cos(a),cx+(R-0.38)*np.cos(a)],[cy+R*np.sin(a),cy+(R-0.38)*np.sin(a)],color="#444",lw=4,solid_capstyle="butt")
for _ in range(34):
    a=rng.random()*2*np.pi; rr=rng.random()*(R-0.1); ax.add_patch(Circle((cx+rr*np.cos(a),cy+rr*np.sin(a)),0.04,fc="#c0392b",ec="k",lw=.4))
ax.set_xlim(0,W); ax.set_ylim(0,H)
save(fig,"c3")
