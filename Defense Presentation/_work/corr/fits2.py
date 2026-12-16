import numpy as np, warnings
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
a=np.load("full_rows.npy"); T,phi,Re,Pr,h,f,eta,act=[a[:,i] for i in range(8)]
idx=np.arange(54); Rei=np.tile(np.repeat(np.arange(6),3),3); phj=np.tile(np.arange(3),18)
flag=np.zeros(54,bool)
for k in range(54):
    i,j=Rei[k],phj[k]
    if (j==0 and i in (2,3,5)) or (j==1 and i in (4,5)) or (j==2 and i==2): flag[k]=True
clean=~flag; print("clean points",clean.sum())
def stats(y,p):
    r2=1-((y-p)**2).sum()/((y-y.mean())**2).sum(); d=abs(p-y)/abs(y)*100; return round(r2,4),round(d.max(),2),round(d.mean(),2)
def fit(model,y,p0s,tries=200,seed=1,m=None):
    m=np.ones(len(y),bool) if m is None else m
    rng=np.random.default_rng(seed); best=None
    for k in range(tries):
        p0=p0s(rng)
        try: r=least_squares(lambda p:((model(p)-y)/y)[m],p0,method="lm",max_nfev=6000)
        except Exception: continue
        if not np.isfinite(r.cost): continue
        if best is None or r.cost<best.cost: best=r
    return best
phi_=phi/100
# log-linear baseline for h
X=np.c_[np.ones(54),np.log(Re),np.log(Pr),np.log(T),phi]; 
for name,m in (("all",np.ones(54,bool)),("clean",clean)):
    b=np.linalg.lstsq(X[m],np.log(h)[m],rcond=None)[0]; p=np.exp(X@b); print("h loglin",name,np.round(b,3),stats(h[m],p[m]))
    for nm,y in (("f",f),("eta",eta)):
        pass

print("---- mirror-style h forms")
def run(label,model,y,p0s,mask,tries=300):
    b=fit(model,y,p0s,tries=tries,m=mask)
    if b is None: print(label,"failed"); return None
    p=model(b.x); print(label,"fit-set",stats(y[mask],p[mask]),"all",stats(y,p)); return b
U=lambda lo,hi:(lambda rng:rng.uniform(lo,hi))
Hm=lambda p:p[0]*Re**p[1]+p[2]*(Pr/(1-phi_))**p[3]+p[4]/T**p[5]+p[6]*Re*phi_
rgH=lambda rng:[10**rng.uniform(-6,-2),rng.uniform(0.9,2),10**rng.uniform(-3,1),rng.uniform(-3,3),10**rng.uniform(1,5)*rng.choice([-1,1]),rng.uniform(0.2,3),rng.uniform(-0.3,0.3)]
bH=run("H1 mirror (clean)",Hm,h,rgH,clean,500)
print(np.round(bH.x,6) if bH is not None else "")
H2=lambda p:p[0]*Re**p[1]*(Pr/(1-phi_))**p[2]+p[3]/T**p[4]+p[5]*Re*phi_
rgH2=lambda rng:[10**rng.uniform(-3,1),rng.uniform(0.6,1),rng.uniform(-1,0.5),10**rng.uniform(1,5)*rng.choice([-1,1]),rng.uniform(0.2,3),rng.uniform(-0.1,0.1)]
bH2=run("H2 product+sum (clean)",H2,h,rgH2,clean,500); print(np.round(bH2.x,6))
