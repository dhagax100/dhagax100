import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"]="serif"; plt.rcParams["font.serif"]=["Liberation Serif"]
out=sys.argv[1]
Re=[5000,10000,15000,20000,25000,30000]
smooth=[36.45,35.69,35.42,35.28,35.19,35.13]
g1=[0.34,0.15,0.10,0.07,0.06,0.05]; g2=[0.32,0.14,0.09,0.07,0.06,0.05]
BLUE="#0070C0"; GREEN="#00B050"; RED="#C00000"; NAVY="#1F3864"
fig=plt.figure(figsize=(6.9,4.9),dpi=300); ax=fig.add_axes([0.12,0.36,0.85,0.52])
x=np.arange(6); w=0.38
ax.add_patch(plt.Rectangle((-0.5,0),1,0.46,fc="#FFF4D6",ec="none",zorder=0))
ax.bar(x-w/2,g1,w,color=BLUE,label="Improved geometry"); ax.bar(x+w/2,g2,w,color=GREEN,label="Improved geometry + Ag-MgO 1 %")
for xi,v in zip(x-w/2,g1): ax.text(xi+0.15,v+0.008,f"+{v:.2f}",ha="right",fontsize=12,color=BLUE,fontweight="bold" if v>0.3 else None)
for xi,v in zip(x+w/2,g2): ax.text(xi-0.15,v+0.008,f"+{v:.2f}",ha="left",fontsize=12,color="#007A33",fontweight="bold" if v>0.3 else None)
ax.set_ylim(0,0.46); ax.set_xlim(-0.5,5.5); ax.set_xticks(x); ax.set_xticklabels([f"{r:,}" for r in Re],fontsize=12)
ax.set_xlabel("Reynolds number",fontsize=13); ax.set_ylabel("Gain over the smooth tube (points)",fontsize=13); ax.tick_params(axis="y",labelsize=12)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.legend(loc="upper right",fontsize=12,frameon=False)
fig.text(0.12,0.93,"Exergetic efficiency gain over the smooth tube",fontsize=15,fontweight="bold",color=NAVY)
fig.text(0.12,0.175,"Smooth tube, exergetic efficiency (%)",fontsize=12,fontweight="bold",color=RED)
for xi,v in zip(x,smooth): fig.text(0.12+0.85*(xi+0.5)/6,0.07,f"{v:.1f}",ha="center",fontsize=14,color=RED,fontweight="bold")
fig.add_artist(plt.Line2D([0.12,0.97],[0.155,0.155],color=RED,lw=1))
fig.savefig(out+"_gain.png",facecolor="white"); plt.close(fig)
fig=plt.figure(figsize=(5.9,3.0),dpi=300); ax=fig.add_axes([0.52,0.20,0.45,0.62])
names=["Okonkwo 2018\n(converging-diverging)","Okonkwo 2018\n(with Al\u2082O\u2083 oil)","This work, Re = 30,000","This work, Re = 5,000"]
vals=[0.65,0.73,0.14,0.94]; cols=["#8A8F98","#8A8F98",GREEN,GREEN]
y=np.arange(4)[::-1]
ax.barh(y,vals,color=cols,height=0.62)
for yi,v in zip(y,vals): ax.text(v+0.02,yi,f"+{v:.2f} %",va="center",fontsize=12,fontweight="bold")
ax.set_yticks(y); ax.set_yticklabels(names,fontsize=12); ax.set_xlim(0,1.35); ax.set_xticks([])
for s in ("top","right","bottom"): ax.spines[s].set_visible(False)
fig.text(0.02,0.92,"Exergy gain, % (different conditions)",fontsize=13,fontweight="bold",color=NAVY)
fig.savefig(out+"_lit.png",facecolor="white"); plt.close(fig)
