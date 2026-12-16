import numpy as np, warnings
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
a=np.load("full_rows.npy"); T,phi,Re,Pr,h,f,eta,act=[a[:,i] for i in range(8)]
phi_=phi/100
def stats(y,p):
    r2=1-((y-p)**2).sum()/((y-y.mean())**2).sum(); d=abs(p-y)/abs(y)*100; return r2,d.max(),d.mean()
def fit(model,y,p0s,lo=None,hi=None,rel=True,tries=300,seed=0):
    rng=np.random.default_rng(seed); best=None
    for k in range(tries):
        p0=p0s(rng)
        try:
            r=least_squares(lambda p:(model(p)-y)/(y if rel else 1),p0,method="trf",max_nfev=4000,bounds=(lo if lo is not None else -np.inf,hi if hi is not None else np.inf))
        except Exception: continue
        if not np.isfinite(r.cost): continue
        if best is None or r.cost<best.cost: best=r
    return best
# ---- h : mirror form  a1 Re^b1 + a2 (Pr/(1-phi))^b2 + a3/T^b3 + a4 Re phi
mh=lambda p:p[0]*Re**p[1]+p[2]*(Pr/(1-phi_))**p[3]+p[4]/T**p[5]+p[6]*Re*phi_
rg=lambda rng:[10**rng.uniform(-6,-1),rng.uniform(0.8,2),10**rng.uniform(-3,1),rng.uniform(0.2,3),10**rng.uniform(2,5),rng.uniform(0.2,2),10**rng.uniform(-3,0)]
b=fit(mh,h,rg,tries=400); print("h mirror",np.round(b.x,5),stats(h,mh(b.x)))
