import numpy as np, warnings, sys
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
exec(open("fits2.py").read().split("# log-linear baseline")[0])
phi_=phi/100
def run(label,model,y,p0s,mask,tries=120):
    b=fit(model,y,p0s,tries=tries,m=mask)
    if b is None: print(label,"failed",flush=True); return None
    p=model(b.x); print(label,"fit-set",stats(y[mask],p[mask]),"all",stats(y,p),"\n   params",np.array2string(b.x,precision=6),flush=True); return b
# f
Fm=lambda p:p[0]*(Pr/(1-phi_))**p[1]+p[2]*T**p[3]/Re**p[4]
rgF=lambda rng:[10**rng.uniform(-4,-1),rng.uniform(-1,1),10**rng.uniform(-3,2),rng.uniform(-1,3),rng.uniform(0.2,1.5)]
run("F1 mirror (clean)",Fm,f,rgF,clean)
F2=lambda p:p[0]/Re**p[1]*(1+p[2]*phi_/(1-phi_)+p[3]*(phi_/(1-phi_))**2)
rgF2=lambda rng:[10**rng.uniform(-3,0),rng.uniform(0.1,0.5),rng.uniform(-20,20),rng.uniform(-200,200)]
run("F2 Re-power x phi poly (clean)",F2,f,rgF2,clean)
F3=lambda p:p[0]/Re**p[1]+p[2]*phi_**p[3]/Re**p[4]
rgF3=lambda rng:[10**rng.uniform(-3,0),rng.uniform(0.1,0.5),10**rng.uniform(-3,0),rng.uniform(0.5,2),rng.uniform(0.1,0.8)]
run("F3 sum Re powers (clean)",F3,f,rgF3,clean)
# eta
Tt=(T-300)/1000
E1=lambda p:p[0]+p[1]*Re**p[2]-p[3]*Tt**p[4]+p[5]*phi_
rgE=lambda rng:[rng.uniform(40,90),10**rng.uniform(-6,-1),rng.uniform(0.3,1.2),rng.uniform(10,100),rng.uniform(0.5,3),rng.uniform(-50,50)]
run("E1 mirror (clean)",E1,eta,rgE,clean)
E2=lambda p:p[0]+p[1]*Re**p[2]-p[3]*Tt**p[4]/Re**p[5]+p[6]*phi_
rgE2=lambda rng:[rng.uniform(40,90),10**rng.uniform(-6,-1),rng.uniform(0.3,1.2),10**rng.uniform(0,3),rng.uniform(0.5,3),rng.uniform(0,0.5),rng.uniform(-50,50)]
run("E2 interaction (clean)",E2,eta,rgE2,clean)
E3=lambda p:p[0]+p[1]*Re**p[2]-p[3]*Tt**p[4]*(1-p[5]*Re**p[6])+p[7]*phi_
rgE3=lambda rng:[rng.uniform(40,90),10**rng.uniform(-6,-1),rng.uniform(0.3,1.2),rng.uniform(10,100),rng.uniform(0.5,3),10**rng.uniform(-3,0),rng.uniform(0.1,0.6),rng.uniform(-50,50)]
run("E3 (clean)",E3,eta,rgE3,clean)
