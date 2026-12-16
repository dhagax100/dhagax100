import numpy as np, warnings
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
exec(open("fits3.py").read().split("# f\n")[0])
def runb(label,model,y,p0s,mask,lo,hi,tries=150):
    rng=np.random.default_rng(3);best=None
    for k in range(tries):
        p0=np.clip(p0s(rng),np.array(lo)+1e-9,np.array(hi)-1e-9)
        try:r=least_squares(lambda p:((model(p)-y)/y)[mask],p0,bounds=(lo,hi),max_nfev=3000)
        except Exception:continue
        if best is None or r.cost<best.cost:best=r
    p=model(best.x);print(label,stats(y[mask],p[mask]),"all",stats(y,p),np.array2string(best.x,precision=6),flush=True);return best
F3=lambda p:p[0]/Re**p[1]+p[2]*phi_**p[3]/Re**p[4]
rg=lambda rng:[10**rng.uniform(-3,0),rng.uniform(0.1,0.5),10**rng.uniform(-3,0),rng.uniform(0.5,2),rng.uniform(0.1,0.8)]
runb("F3 b2 in [0.5,2]",F3,f,rg,clean,[1e-6,0.05,-1e7,0.5,0.05],[1e3,1.5,1e7,2.0,2.5])
F6=lambda p:p[0]/Re**p[1]+p[2]*phi_**p[3]/Re**p[4]+p[5]*phi_*Re**p[6]
rg6=lambda rng:rg(rng)+[10**rng.uniform(-4,0),rng.uniform(-1,0.5)]
runb("F6 +phi Re term",F6,f,rg6,clean,[1e-6,0.05,-1e7,0.5,0.05,-1e3,-2],[1e3,1.5,1e7,2.0,2.5,1e3,1.5])
