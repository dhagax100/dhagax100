import numpy as np, warnings
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
exec(open("fits3.py").read().split("# f\n")[0])
def rr(label,model,y,p0s,mask,tries=200):
    b=fit(model,y,p0s,tries=tries,m=mask); p=model(b.x)
    print(label,stats(y[mask],p[mask]),"all",stats(y,p),np.array2string(b.x,precision=6),flush=True); return b
G1=lambda p:p[0]/Re**p[1]-p[2]/Re**p[3]
rg=lambda rng:[10**rng.uniform(-2,1),rng.uniform(0.2,0.8),10**rng.uniform(2,6),rng.uniform(1,2.5)]
rr("F-phi-free two-term",G1,f,rg,clean)
rr("F-phi-free two-term (all points)",G1,f,rg,np.ones(54,bool))
G2=lambda p:p[0]/Re**p[1]
rr("F single power",G2,f,lambda rng:[10**rng.uniform(-2,1),rng.uniform(0.1,0.8)],clean)
# eta all-points fit
E4=lambda p:p[0]+p[1]*np.log(Re)-p[2]*((T-300)/1000)**p[3]/Re**p[4]+p[5]*phi_
rgE4=lambda rng:[rng.uniform(-50,80),rng.uniform(0,10),10**rng.uniform(2,5),rng.uniform(0.5,3),rng.uniform(0,1),rng.uniform(-50,50)]
rr("E4 all points",E4,eta,rgE4,np.ones(54,bool),150)
