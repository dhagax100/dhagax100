import numpy as np, openpyxl
wb=openpyxl.load_workbook("rcorr/corr_raw.xlsx",data_only=True)
n=wb["Actual400"]["B35"].value; c=wb["Actual400"]["B36"].value
def base(T):
    rho=1105.702-0.4153495*T; cp=1107.798+1.7088*T; k=0.190021-1.875266e-4*T-5.753496e-10*T*T
    mu=8.486612e-2-5.541277e-4*T+1.388458e-6*T**2-1.566584e-9*T**3+6.672331e-13*T**4
    return rho,cp,k,mu
def hnf(T,phi):
    p=phi/100; rho,cp,k,mu=base(T); rh=(1-p)*rho+p/2*10500+p/2*3580
    cph=((1-p)*rho*cp+p/2*10500*235+p/2*3580*955)/rh
    return rh,cph,k*(1+3.37*p),mu*(1+1.9*p+471.4*p*p)
def Pr(T,phi): rho,cp,k,mu=hnf(T,phi); return mu*cp/k
Re=[5000,10000,15000,20000,25000,30000]; phis=[0.5,1,2]
wc=openpyxl.load_workbook("rc/concen.xlsx",data_only=True)["h"]
H500=np.array([[wc.cell(r,2+j).value for j in range(3)] for r in range(39,45)],float)
Tw500=np.array([[wc.cell(r,2+j).value for j in range(3)] for r in range(19,25)],float)
Tout500=np.array([[wc.cell(r,2+j).value for j in range(3)] for r in range(9,15)],float)
FF=np.load("F500.npy")
dP0=[4.3182269,14.685744,30.185381,48.654604,68.75626,91.279168]; m0=[0.20882601,0.41765202,0.62647803,0.83530404,1.04413,1.2529561]
D=0.066;L=2.0;rho0=747.2;A=np.pi/4*D*D
f0=[2*(dp*D/(4*L))/(rho0*(m/(rho0*A))**2) for dp,m in zip(dP0,m0)]
Qu=15656.891;q=37764.874;Aa=19.31;Ib=1000;Ta=300;eps=0.095;sig=5.670374e-8;Ao=np.pi*0.07*2;Tsky=0.0552*Ta**1.5;hv=4*2**0.58*0.07**-0.42;fa=0.9713521
pin1=[9.5845491,26.595307,76.42568,99.316052,122.206424,145.096796]; mm1=[0.21991858,0.43983715,0.65975573,0.8796743,1.099593,1.319511]
def eta_from(Twl,m,rho,dp):
    hr=eps*sig*(Twl+Tsky)*(Twl**2+Tsky**2); Ql=Ao*(hr*(Twl-Tsky)+hv*(Twl-Ta)); return (Qu-Ql-m/rho*dp/0.3)/(Aa*Ib)*100
rows=[]
for T in (400,500,600):
    for i,r in enumerate(Re):
        for j,p in enumerate(phis):
            act=(T==500)
            if T==500:
                h=H500[i,j]; Twl=Tw500[i,j]; m=mm1[i]; rho=810.13; dp=pin1[i]
            else:
                h=H500[i,j]*(hnf(T,p)[2]/hnf(500,p)[2])*(Pr(T,p)/Pr(500,p))**n
                rho_,cp,k,mu=hnf(T,p); m=r*np.pi*D*mu/4*fa; dT=Qu/(m*cp); Tb=T+dT/2; Twl=Tb+q/h
                rho=rho_; dp=pin1[i]*c*(mu**2/rho_)/(hnf(500,1)[3]**2/hnf(500,1)[0])
            rr=r; hh=h; ac=act
            if T==400 and i==0 and j==1: rr=4849.4; hh=211.8647; Twl=586.11595; m=0.58641503; rho=1000.5666; dp=55.139539; ac=True
            e=eta_from(Twl,m,rho,dp)
            rows.append((T,p,rr,Pr(T,p),hh,FF[i,j]*f0[i],e,1 if ac else 0))
np.save("full_rows.npy",np.array(rows)); print(np.array(rows).shape)
