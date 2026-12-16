"""Render slide equations to transparent PNG (Times-matched math via newtx)."""
import os, subprocess, sys
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "..", "_work", "eq")
os.makedirs(OUT, exist_ok=True)

EQ = {
    # background
    "pec_bg": r"\mathit{PEC}=\dfrac{\mathit{Nu}/\mathit{Nu}_{s}}{\left(f/f_{s}\right)^{1/3}}",
    # governing
    "mass": r"\dfrac{\partial(\rho u_i)}{\partial x_i}=0",
    "mom": r"\dfrac{\partial(\rho u_i u_j)}{\partial x_j}=-\dfrac{\partial P}{\partial x_i}+\dfrac{\partial}{\partial x_j}\left[\mu\left(\dfrac{\partial u_i}{\partial x_j}+\dfrac{\partial u_j}{\partial x_i}\right)-\rho\,\overline{u_i'u_j'}\right]",
    "energy": r"\dfrac{\partial(\rho u_j C_p T)}{\partial x_j}=\dfrac{\partial}{\partial x_j}\left[k_f\dfrac{\partial T}{\partial x_j}+\dfrac{\mu_t}{\sigma_{h,t}}\dfrac{\partial(C_pT)}{\partial x_j}\right]+\Phi",
    "mut": r"\mu_t=\rho\, C_\mu\,\dfrac{k^2}{\varepsilon}",
    "keq": r"\dfrac{\partial(\rho k u_j)}{\partial x_j}=\dfrac{\partial}{\partial x_j}\left[\left(\mu+\dfrac{\mu_t}{\sigma_k}\right)\dfrac{\partial k}{\partial x_j}\right]+G_k-\rho\varepsilon",
    "epseq": r"\dfrac{\partial(\rho\varepsilon u_j)}{\partial x_j}=\dfrac{\partial}{\partial x_j}\left[\left(\mu+\dfrac{\mu_t}{\sigma_\varepsilon}\right)\dfrac{\partial \varepsilon}{\partial x_j}\right]+\rho C_1 S\varepsilon-\rho C_2\dfrac{\varepsilon^2}{k+\sqrt{\nu\varepsilon}}",
    "do": r"\dfrac{dI(\vec r,\vec s)}{ds}+(a+\sigma_s)I(\vec r,\vec s)=a n^2\dfrac{\sigma T^4}{\pi}+\dfrac{\sigma_s}{4\pi}\int_0^{4\pi} I(\vec r,\vec s\,')\,\Phi(\vec s,\vec s\,')\,d\Omega'",
    # boundary
    "flux": r"q(\theta)=a_0+a_1\cos(\omega\theta)+b_1\sin(\omega\theta)+a_2\cos(2\omega\theta)+b_2\sin(2\omega\theta)",
    "lcr": r"\mathit{LCR}=\dfrac{q(\theta)}{\mathit{DNI}}",
    "twist": r"\theta(z)=\dfrac{2\pi z}{P_t}",
    # nanofluid
    "rho_nf": r"\rho_{hnf}=(1-\phi_p)\rho_{bf}+\phi_{p1}\rho_{p1}+\phi_{p2}\rho_{p2}",
    "cp_nf": r"(C_p)_{hnf}=\dfrac{(1-\phi_p)\rho_{bf}C_{p,bf}+\phi_{p1}\rho_{p1}C_{p1}+\phi_{p2}\rho_{p2}C_{p2}}{\rho_{hnf}}",
    "k_nf": r"k_{hnf}=k_{bf}\left(1+C_k\,\varphi\right)",
    "mu_nf": r"\mu_{hnf}=\mu_{bf}\left(1+a\varphi+b\varphi^2\right)",
    # performance
    "nu": r"\mathit{Nu}=\dfrac{h\,d_{ri}}{k_f},\qquad h=\dfrac{q''}{T_{ri}-T_b}",
    "f": r"f=\dfrac{2\tau_w}{\rho\,u_m^2}",
    "pec": r"\mathit{PEC}=\dfrac{\mathit{Nu}_w/\mathit{Nu}_o}{\left(f_w/f_o\right)^{1/3}}",
    "pech": r"\mathit{PEC}(h)=\dfrac{h/h_0}{\left(f/f_0\right)^{1/3}}",
    "sgen": r"S_{gen}^{T}=S_{gen}^{F}+S_{gen}^{H}",
    "be": r"\mathit{Be}=\dfrac{S_{gen}^{H}}{S_{gen}^{T}}",
    "ns": r"N_s=\dfrac{\left(S_{gen}^{T}\right)_w}{\left(S_{gen}^{T}\right)_o}",
    "etath": r"\eta_{th}=\dfrac{\dot Q_u-Q_{loss}-P_p/\eta_{el}}{A_a I_b}",
    "qloss": r"Q_{loss}=A_o\left[h_r\left(T_{wo}-T_{sky}\right)+h_v\left(T_{wo}-T_{amb}\right)\right]",
    "etaex": r"\eta_{ex}=\dfrac{\dot m C_p\left[(T_{out}-T_{in})-T_{amb}\ln\left(\dfrac{T_{out}}{T_{in}}\right)\right]}{A_a I_b\left[1+\dfrac{1}{3}\left(\dfrac{T_{amb}}{T_s}\right)^4-\dfrac{4}{3}\,\dfrac{T_{amb}}{T_s}\right]}",
    # correlations
    "corr_h": r"\dfrac{h}{h_0}=1.234-0.501\,\mathit{Re}^{*}+0.204\,\mathit{Re}^{*2}+0.595\,\varphi-0.157\,\varphi^{2}-0.123\,\mathit{Re}^{*}\varphi",
    "corr_f": r"\dfrac{f}{f_0}=1.020-0.030\,\mathit{Re}^{*}-0.025\,\mathit{Re}^{*2}+0.227\,\varphi-0.124\,\varphi^{2}+0.049\,\mathit{Re}^{*}\varphi",
    "corr_eta": r"\eta_{th}=2.775+6.528\,\ln(\mathit{Re})",
    "corr_h2": r"h=0.022954\,\mathit{Re}^{0.83948}\left(\dfrac{\mathit{Pr}}{1-\varphi}\right)^{0.50208}+\dfrac{1.3754\times10^{6}}{T_{in}^{1.711}}-0.013801\,\mathit{Re}\,\varphi",
    "corr_f2": r"f=\dfrac{3.1983}{\mathit{Re}^{0.58154}}-\dfrac{2.1851\times10^{7}}{\mathit{Re}^{2.5553}}",
    "corr_eta2": r"\eta_{th}=62.561+1.3092\,\ln(\mathit{Re})-16904\,\dfrac{\left(\dfrac{T_{in}-300}{1000}\right)^{1.6964}}{\mathit{Re}^{0.49334}}+30.397\,\varphi",
    "restar": r"\mathit{Re}^{*}=\mathit{Re}/10{,}000",
    # validation
    "gniel": r"\mathit{Nu}=\dfrac{(f/8)(\mathit{Re}-1000)\mathit{Pr}}{1+12.7\,(f/8)^{1/2}\left(\mathit{Pr}^{2/3}-1\right)}",
    "petuk": r"f=\left(0.79\ln\mathit{Re}-1.64\right)^{-2}",
}

TEMPLATE = r"""\documentclass[border=1pt]{standalone}
\usepackage{newtxtext,newtxmath}
\usepackage{amsmath}
\begin{document}
\fontsize{20}{24}\selectfont
$\displaystyle %s$
\end{document}
"""


def render(name, tex):
    base = os.path.join(OUT, name)
    with open(base + ".tex", "w") as f:
        f.write(TEMPLATE % tex)
    subprocess.run(["pdflatex", "-interaction=nonstopmode", name + ".tex"], cwd=OUT,
                   stdout=subprocess.DEVNULL, check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "600", "-singlefile", name + ".pdf", name], cwd=OUT, check=True)
    im = Image.open(base + ".png").convert("L")
    # dark navy text on transparent background
    alpha = im.point(lambda v: 255 - v)
    out = Image.new("RGBA", im.size, (26, 26, 26, 0))
    out.putalpha(alpha)
    out.save(base + ".png")
    for ext in (".aux", ".log", ".tex", ".pdf"):
        try:
            os.remove(base + ext)
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    for k, v in EQ.items():
        render(k, v)
    print("rendered", len(EQ))
