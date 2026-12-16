import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle
plt.rcParams["font.family"]="serif"; plt.rcParams["font.serif"]=["Times New Roman","Liberation Serif","DejaVu Serif"]
out=sys.argv[1]
NAVY="#1f3864"; RED="#a31b1b"; GREEN="#0e7a55"
# ---------- left: where the problem is ----------
fig=plt.figure(figsize=(6.3,4.3),dpi=300); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(-0.45,5.85); ax.set_ylim(0,4.5); ax.axis("off")
ax.add_patch(Rectangle((0.1,3.55),4.0,0.6,fc="#7b2d2d",ec="none"))
ax.text(2.1,3.85,"Hot absorber wall (939 K)",ha="center",va="center",color="w",fontsize=13,fontweight="bold")
# thermal boundary layer gradient
g=np.linspace(0,1,100).reshape(-1,1)
ax.imshow(g,extent=(0.1,4.1,2.45,3.55),cmap="YlOrRd_r",aspect="auto",zorder=1,vmin=-0.2,vmax=1.3)
ax.set_xlim(-0.45,5.85); ax.set_ylim(0,4.5)
ax.add_patch(Rectangle((0.1,0.35),4.0,2.1,fc="#d6e8f7",ec="none"))
ax.add_patch(Rectangle((0.1,0.35),4.0,3.8,fc="none",ec=NAVY,lw=1.5))
ax.plot([0.1,4.1],[2.45,2.45],ls="--",color=NAVY,lw=1.5)
ax.text(2.1,2.98,"Thermal boundary layer",ha="center",va="center",fontsize=13,fontweight="bold",color=NAVY)
ax.text(2.1,2.68,"heat crosses by slow conduction",ha="center",va="center",fontsize=12,color=NAVY)
ax.text(2.1,0.62,"Fluid core: mixed by turbulence, ~540 K",ha="center",va="center",fontsize=12,fontweight="bold",color=NAVY)
for cx,cy in [(0.9,1.6),(2.1,1.35),(3.3,1.65)]:
    t=np.linspace(0.3,5.6,60); ax.plot(cx+0.38*np.cos(t),cy+0.3*np.sin(t),color="#2f55a4",lw=2)
    ax.add_patch(FancyArrowPatch((cx+0.38*np.cos(5.6),cy+0.3*np.sin(5.6)),(cx+0.38*np.cos(5.9),cy+0.3*np.sin(5.9)),arrowstyle="-|>",mutation_scale=14,color="#2f55a4"))
# sunlight
for x in (0.6,1.35,2.1,2.85,3.6):
    ax.add_patch(FancyArrowPatch((x,4.45),(x,4.2),arrowstyle="-|>",mutation_scale=14,color="#e8a000",lw=2))
ax.add_patch(FancyArrowPatch((4.95,2.55),(4.15,2.95),arrowstyle="simple,head_width=24,head_length=24,tail_width=10",color=RED,zorder=5))
ax.text(5.0,2.1,"THE PROBLEM",ha="center",fontsize=13,fontweight="bold",color=RED)
ax.text(5.0,1.8,"heat is stuck\nin this layer",ha="center",va="top",fontsize=12,color=RED)
ax.annotate("",xy=(-0.2,3.55),xytext=(-0.2,2.45),arrowprops=dict(arrowstyle="<->",color=NAVY,lw=2))
ax.text(5.0,0.95,"\u0394T \u2248 400 K\nwall to fluid core",ha="center",va="center",fontsize=12,color=NAVY,fontweight="bold")
fig.savefig(out+"_left.png",transparent=True); plt.close(fig)

# ---------- right: cause and two fixes ----------
fig=plt.figure(figsize=(6.0,3.3),dpi=300); ax=fig.add_axes([0,0,1,1]); ax.axis("off")
ax.set_xlim(0,6); ax.set_ylim(0,3.3)
def panel(x,w,title,col,fn):
    ax.add_patch(Rectangle((x,0.05),w,3.2,fc="#f4f7fb",ec=col,lw=2))
    ax.add_patch(Rectangle((x,2.75),w,0.5,fc=col,ec=col))
    ax.text(x+w/2,3.0,title,ha="center",va="center",color="w",fontsize=13,fontweight="bold")
    fn(x,w)
def base(x,w,thick):
    ax.add_patch(Rectangle((x+0.1,2.1),w-0.2,0.35,fc="#7b2d2d"))
    ax.add_patch(Rectangle((x+0.1,2.1-thick),w-0.2,thick,fc="#f6b26b"))
    ax.add_patch(Rectangle((x+0.1,0.9),w-0.2,2.1-thick-0.9,fc="#d6e8f7"))
def conv(x,w):
    base(x,w,0.75)
    ax.text(x+w/2,1.55,"thick layer",ha="center",fontsize=12,color=NAVY,fontweight="bold")
    ax.text(x+w/2,0.5,"Oil conducts\nheat poorly\n$k\\approx0.096$",ha="center",va="center",fontsize=12,color=RED,fontweight="bold")
def prom(x,w):
    base(x,w,0.3)
    ax.add_patch(Rectangle((x+0.75,1.0),0.4,0.4,fc="#555555",ec="k",angle=45,rotation_point="center"))
    ax.text(x+w/2,1.65,"thin layer",ha="center",fontsize=12,color=NAVY,fontweight="bold")
    ax.text(x+w/2,0.5,"Insert a promoter\nin the tube",ha="center",va="center",fontsize=12,color=GREEN,fontweight="bold")
def nano(x,w):
    base(x,w,0.75)
    rng=np.random.default_rng(3)
    for _ in range(22):
        ax.add_patch(Circle((x+0.2+rng.random()*(w-0.4),0.95+rng.random()*1.4),0.055,fc="#c0c0c0" if rng.random()<.5 else "#e0b030",ec="k",lw=.4))
    ax.text(x+w/2,0.5,"Add nanoparticles\nto the fluid\n(higher $k$)",ha="center",va="center",fontsize=12,color=GREEN,fontweight="bold")
w=1.9
panel(0.05,w,"Today",RED,conv)
panel(0.05+w+0.1,w,"Fix 1",GREEN,prom)
panel(0.05+2*(w+0.1),w,"Fix 2",GREEN,nano)
fig.savefig(out+"_right.png",transparent=True); plt.close(fig)
