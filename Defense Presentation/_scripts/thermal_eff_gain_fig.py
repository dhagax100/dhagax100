import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"]="serif"; plt.rcParams["font.serif"]=["Liberation Serif"]
out=sys.argv[1]
Re=[5000,10000,15000,20000,25000,30000]
smooth=[52.7,61.9,65.1,66.5,67.4,68.0]            # smooth tube absolute (digitised from the thesis figure, ends exact)
imp=[57.2,63.6,65.4,67.1,67.9,68.4]               # improved + Syltherm (digitised, ends exact)
ag=[57.67,63.75,66.13,67.36,68.55,69.73]          # Ag-MgO 1 % (computed from Fluent loss data)
g1=[round(a-b,1) for a,b in zip(imp,smooth)]; g2=[round(a-b,1) for a,b in zip(ag,smooth)]
print(g1,g2)
BLUE="#0070C0"; GREEN="#00B050"; RED="#C00000"; NAVY="#1F3864"
# ---- left: gain chart
fig=plt.figure(figsize=(6.9,4.9),dpi=300); ax=fig.add_axes([0.11,0.36,0.86,0.52])
x=np.arange(6); w=0.38
b1=ax.bar(x-w/2,g1,w,color=BLUE,label="Improved geometry"); b2=ax.bar(x+w/2,g2,w,color=GREEN,label="Improved geometry + Ag-MgO 1 %")
for xi,v in zip(x-w/2,g1): ax.text(xi,v+0.12,f"+{v:.1f}",ha="center",fontsize=12,fontweight="bold" if v>4 else None,color=BLUE)
for xi,v in zip(x+w/2,g2): ax.text(xi,v+0.12,f"+{v:.1f}",ha="center",fontsize=12,fontweight="bold" if v>4 else None,color="#007A33")
ax.add_patch(plt.Rectangle((-0.5,0),1,6.0,fc="#FFF4D6",ec="none",zorder=0))
ax.set_ylim(0,6.2); ax.set_xlim(-0.5,5.5)
ax.set_xticks(x); ax.set_xticklabels([f"{r:,}" for r in Re],fontsize=12); ax.set_xlabel("Reynolds number",fontsize=13)
ax.set_ylabel("Gain over the smooth tube (points)",fontsize=13); ax.tick_params(axis="y",labelsize=12)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.legend(loc="upper right",fontsize=12,frameon=False)
fig.text(0.11,0.93,"Thermal efficiency gain over the smooth tube",fontsize=15,fontweight="bold",color=NAVY)
# smooth tube absolute strip
fig.text(0.11,0.175,"Smooth tube, thermal efficiency (%)",fontsize=12,fontweight="bold",color=RED)
for xi,v in zip(x,smooth):
    fig.text(0.11+0.86*(xi+0.5)/6,0.07,f"{v:.1f}",ha="center",fontsize=14,color=RED,fontweight="bold")
fig.add_artist(plt.Line2D([0.11,0.97],[0.155,0.155],color=RED,lw=1))
fig.savefig(out+"_gain.png",facecolor="white"); plt.close(fig)
# ---- right: literature comparison
fig=plt.figure(figsize=(5.9,3.0),dpi=300); ax=fig.add_axes([0.47,0.20,0.50,0.62])
names=["Bellos 2017b\n(internal fins)","Khan 2020\n(twisted tape)","Ahmed and Natarajan\n2019 (rings)","This work, Re = 30,000","This work, Re = 5,000"]
vals=[0.82,1.17,2.50,1.7,5.0]; cols=["#8A8F98"]*3+[GREEN,GREEN]
y=np.arange(5)[::-1]
ax.barh(y,vals,color=cols,height=0.62)
for yi,v in zip(y,vals): ax.text(v+0.08,yi,f"+{v:.2f}".rstrip("0").rstrip(".") if v<3 else f"+{v:.1f}",va="center",fontsize=12,fontweight="bold")
ax.set_yticks(y); ax.set_yticklabels(names,fontsize=12); ax.set_xlim(0,6.3); ax.set_xticks([])
for s in ("top","right","bottom"): ax.spines[s].set_visible(False)
fig.text(0.02,0.92,"Efficiency gain in points (different conditions)",fontsize=13,fontweight="bold",color=NAVY)
fig.savefig(out+"_lit.png",facecolor="white"); plt.close(fig)
