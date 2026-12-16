"""Physical model figures. (a) and (c) use the user's CAD images (cropped, dimensioned in engineering style); (b) side view and the front view are vector drawings.
Usage: python3 physical_model_fig.py IMAGE_DIR OUT_LEFT.png OUT_FRONT.png   (IMAGE_DIR holds 768/769/770.png)"""
import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
src,out,out2=sys.argv[1:4]
plt.rcParams.update({"font.family":"serif","font.serif":["Liberation Serif"],"mathtext.fontset":"stix"})
NAVY="#1F3864"; K="#1A1A1A"
A=Image.open(f"{src}/769.png").convert("RGB").crop((380,60,1600,860))
C=Image.open(f"{src}/770.png").convert("RGB").crop((250,110,1540,800))
DIM=dict(arrowstyle="<|-|>",color=K,lw=1.3,mutation_scale=12,shrinkA=0,shrinkB=0)
def dim(ax,p,q,text,tpos,fs=14,rot=0):
    ax.annotate("",xy=q,xytext=p,arrowprops=DIM)
    ax.text(*tpos,text,fontsize=fs,ha="center",va="center",color=K,rotation=rot,bbox=dict(boxstyle="round,pad=0.1",fc="white",ec="none",alpha=.9))
def ext(ax,p,q,lw=0.9): ax.plot([p[0],q[0]],[p[1],q[1]],color=K,lw=lw)
# ---------------- left figure ----------------
fig=plt.figure(figsize=(7.8,5.6),dpi=400)
ax_a=fig.add_axes([0.0,0.50,0.50,0.50]); ax_c=fig.add_axes([0.51,0.50,0.49,0.50]); ax_b=fig.add_axes([0.0,0.0,1.0,0.44])
ax_a.imshow(A); ax_a.axis("off"); ax_c.imshow(C); ax_c.set_xlim(0,830); ax_c.set_ylim(700,140); ax_c.axis("off")
BOX=dict(boxstyle="round,pad=0.18",fc="white",ec="none",alpha=0.9); ARROW=dict(arrowstyle="-|>",color=NAVY,lw=1.6)
def lab(ax,text,tip,pos): ax.annotate(text,xy=tip,xytext=pos,fontsize=13,fontweight="bold",color=K,ha="center",va="center",bbox=BOX,arrowprops=ARROW)
lab(ax_a,"Hollow core",(310,410),(200,120)); lab(ax_a,"Promoter (HTSP)",(460,470),(900,640)); lab(ax_a,"Annular gap",(262,665),(230,760))
ax_a.text(0.80,0.0,"(a) Isometric view",transform=ax_a.transAxes,ha="center",va="bottom",fontsize=13,bbox=BOX)
# (c) dimensions on the CAD end face (corners measured on the image)
top,left,bot=np.array([149,359.]),np.array([49,458.]),np.array([142,581.])
v=(left-top)/np.linalg.norm(left-top); nrm=np.array([v[1],-v[0]]);  # outward (up-left)
if nrm@np.array([-1,-1])<0: nrm=-nrm
o=40
for P in (top,left): ext(ax_c,P+6*nrm,P+(o+8)*nrm)
dim(ax_c,top+o*nrm,left+o*nrm,"$d_{po}$",((top+left)/2+(o+26)*nrm))
# t_p on the lower-left wall: arrows from both sides onto the wall thickness
u=(bot-left)/np.linalg.norm(bot-left); n_out=np.array([-u[1],u[0]])
if n_out@np.array([-1,1])<0: n_out=-n_out
O=(left+bot)/2; I=O-9*n_out
ext(ax_c,O-30*u,O-62*u) if False else None
ax_c.annotate("",xy=O,xytext=O+34*n_out,arrowprops=dict(arrowstyle="-|>",color=K,lw=1.4,mutation_scale=10,shrinkA=0,shrinkB=0))
ax_c.annotate("",xy=I,xytext=I-26*n_out,arrowprops=dict(arrowstyle="-|>",color=K,lw=1.4,mutation_scale=12,shrinkA=0,shrinkB=0))
ext(ax_c,O+4*u,O-30*u+0*u) if False else None
ax_c.text(*(O+52*n_out),"$t_p$",fontsize=14,ha="center",va="center",bbox=dict(boxstyle="round,pad=0.1",fc="white",ec="none",alpha=.9))
ax_c.text(0.5,0.0,"(c) Promoter geometry",transform=ax_c.transAxes,ha="center",va="bottom",fontsize=13,bbox=BOX)
# (b) vector side view, one pitch dimensioned
Pt=200.; dpo=16.5; dti=66.; dto=70.; L=2.1*Pt
ax_b.set_xlim(-45,L+25); ax_b.set_ylim(-95,58); ax_b.axis("off"); ax_b.set_aspect("equal",adjustable="datalim")
for y in (dto/2,-dto/2): ax_b.plot([0,L],[y,y],color="#7B2D7B",lw=2)
for y in (dti/2,-dti/2): ax_b.plot([0,L],[y,y],color="#7B2D7B",lw=1.2)
ax_b.plot([-30,L+10],[0,0],color="#7B2D7B",lw=1,ls=(0,(10,3,2,3)))
z=np.linspace(0,L,900); th=2*np.pi*z/Pt
h=dpo/2*(np.abs(np.cos(th))+np.abs(np.sin(th)))
ax_b.fill_between(z,-h,h,color="#D9D2DE",ec="#777",lw=1)
R=dpo/np.sqrt(2); yc=R*np.cos(th+np.pi/4)
ax_b.plot(z,yc,color=NAVY,lw=2.2)
# crests of the highlighted corner: th+pi/4 = 2*pi*k
z0=(-np.pi/4)/(2*np.pi)*Pt+Pt; z1=z0+Pt
yb=-dto/2-22
for zz in (z0,z1): ext(ax_b,(zz,R+2) if False else (zz,-R-2),(zz,yb-8))
dim(ax_b,(z0,yb),(z1,yb),"$P_t$",((z0+z1)/2,yb-0.0),fs=15)
ax_b.plot([z0,z0+0.0],[R,R],"o",color=NAVY,ms=5); ax_b.plot([z1],[R],"o",color=NAVY,ms=5)
ax_b.text((z0+z1)/2,yb-14,"one full turn of the square (360°)",ha="center",va="center",fontsize=12,color=K)
ax_b.annotate("Twisted promoter",xy=(0.28*Pt,dpo/2*1.0),xytext=(0.5*Pt,dto/2+26),fontsize=13,fontweight="bold",ha="center",arrowprops=ARROW,bbox=BOX)
ax_b.text(0.5,0.0,"(b) Side view of the promoter in the tube",transform=ax_b.transAxes,ha="center",va="bottom",fontsize=13,bbox=BOX)
fig.savefig(out,dpi=400,facecolor="white"); plt.close(fig)
# ---------------- front view ----------------
fig=plt.figure(figsize=(4.6,3.0),dpi=400); ax=fig.add_axes([0,0,1,1]); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-72,72); ax.set_ylim(-48,46)
Ri,Ro=31.,35.; half=13.; tp=3.
ax.add_patch(plt.Circle((0,0),Ro,fc="#B9B3C0",ec=K,lw=1.4)); ax.add_patch(plt.Circle((0,0),Ri,fc="#EEF3F9",ec=K,lw=1.4))
ax.add_patch(plt.Rectangle((-half,-half),2*half,2*half,fc="#8E8E96",ec=K,lw=1.4))
ax.add_patch(plt.Rectangle((-half+tp,-half+tp),2*(half-tp),2*(half-tp),fc="white",ec=K,lw=1.2))
ax.plot([-60,60],[0,0],color="#7B2D7B",lw=0.8,ls=(0,(10,3,2,3))); ax.plot([0,0],[-42,34],color="#7B2D7B",lw=0.8,ls=(0,(10,3,2,3)))
def D(p,q,text,tp_,fs=13): dim(ax,p,q,text,tp_,fs)
# d_to below, d_ti above (tangent extension lines)
ext(ax,(-Ro,-Ro*0.0-0.0),(-Ro,-41)); ext(ax,(Ro,0),(Ro,-41)); D((-Ro,-39),(Ro,-39),"$d_{to}$",(0,-39))
ext(ax,(-Ri,0),(-Ri,43)); ext(ax,(Ri,0),(Ri,43)); D((-Ri,41),(Ri,41),"$d_{ti}$",(0,41))
# d_po above the square, inside the annulus
ext(ax,(-half,half+1),(-half,21)); ext(ax,(half,half+1),(half,21)); D((-half,19.5),(half,19.5),"$d_{po}$",(0,23.5)) if False else None
D((-half,19.5),(half,19.5),"",(0,0)); ax.text(0,23.3,"$d_{po}$",ha="center",va="center",fontsize=13,bbox=dict(boxstyle="round,pad=0.05",fc="#EEF3F9",ec="none"))
# d_pi inside the hollow
D((-half+tp,0),(half-tp,0),"",(0,0)); ax.text(0,4.2,"$d_{pi}$",ha="center",va="center",fontsize=13)
# t_p on right wall: arrows from outside onto the thickness, extension lines
for xx in (half-tp,half): ext(ax,(xx,-half-0.5),(xx,-19))
ax.annotate("",xy=(half-tp,-17),xytext=(half-tp-6,-17),arrowprops=dict(arrowstyle="-|>",color=K,lw=1.3,mutation_scale=11,shrinkA=0,shrinkB=0))
ax.annotate("",xy=(half,-17),xytext=(half+6,-17),arrowprops=dict(arrowstyle="-|>",color=K,lw=1.3,mutation_scale=11,shrinkA=0,shrinkB=0))
ax.text(0,-17,"$t_p$",fontsize=13,va="center",ha="center")
ax.text(0,-46.5,"Front view, not to scale",fontsize=12,ha="center",va="center")
fig.savefig(out2,dpi=400,facecolor="white"); plt.close(fig)
