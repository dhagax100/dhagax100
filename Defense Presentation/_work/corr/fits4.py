import numpy as np, warnings
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
exec(open("fits3.py").read().split("# f\n")[0])
Tt=(T-300)/1000
# eta with log form + interaction
E4=lambda p:p[0]+p[1]*np.log(Re)-p[2]*Tt**p[3]/Re**p[4]+p[5]*phi_
rgE4=lambda rng:[rng.uniform(-50,50),rng.uniform(2,10),10**rng.uniform(0,3),rng.uniform(0.5,3),rng.uniform(0,0.6),rng.uniform(-50,50)]
b=run("E4 log+interaction (clean)",E4,eta,rgE4,clean,150)
E5=lambda p:p[0]+p[1]*np.log(Re)-p[2]*Tt**p[3]/Re**p[4]
run("E5 no phi term (clean)",E5,eta,lambda rng:rgE4(rng)[:5],clean,150)
# f forms
F4=lambda p:p[0]/Re**p[1]+p[2]*phi_**p[3]/Re**p[4]+p[5]*Re*phi_
rgF4=lambda rng:[10**rng.uniform(-3,0),rng.uniform(0.1,0.5),10**rng.uniform(-3,1)*rng.choice([-1,1]),rng.uniform(0.3,2),rng.uniform(0.1,1.2),rng.uniform(-1e-5,1e-5)]
run("F4 (clean)",F4,f,rgF4,clean,200)
F5=lambda p:p[0]/Re**p[1]*(1+p[2]*phi_**p[3]*np.exp(-p[4]*Re/10000))
rgF5=lambda rng:[10**rng.uniform(-3,0),rng.uniform(0.1,0.5),rng.uniform(0,50),rng.uniform(0.3,1.5),rng.uniform(0,3)]
run("F5 exp (clean)",F5,f,rgF5,clean,200)
