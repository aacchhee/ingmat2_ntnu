### Løs én gang og forskyv

Vi bruker [trekantpulsen](laplace-01-transform.qmd#triangle-pulse) $f(t)=3r(t)-4r(t-1)+r(t-4)$ med rampe $r(t)=t u(t)$. Vi kaller påvirkningen $f$ for **pådrag** og svaret $y$ for **respons**. La dem henge sammen slik,

$$
y''+3y'+2y=f,\qquad y(0)=y'(0)=0.
$$

Ligningen beskriver for eksempel en seriekrets med spole, motstand og kondensator der $L=1$ H, $R=3\,\Omega$ og $C=0{,}5$ F. Spenningsfallene $Ly''$, $Ry'$ og $y/C$ summerer seg til kildespenningen $f$ i volt. Her er $y$ ladningen på kondensatoren i coulomb og $y'$ strømmen i ampere.

Transformasjonen gir $(s+1)(s+2)Y=F$. En enkelt rampe har transform $1/s^2$, så vi kan samle alt som handler om forsinkelsene i én faktor.

$$
\begin{aligned}
Y(s)&=(3-4e^{-s}+e^{-4s})R_y(s),\\
R_y(s)&=\frac{1}{s^2(s+1)(s+2)}.
\end{aligned}
$$

Her er $R_y$ transformen av responsen på én rampe. Delbrøker gir

$$
R_y(s)=-\frac{3}{4s}+\frac{1}{2s^2}
+\frac{1}{s+1}-\frac{1}{4(s+2)}.
$$

Kall rampesvaret $g$. For $t\geq 0$ er

$$
g(t)=-\frac34+\frac t2+e^{-t}-\frac14e^{-2t}.
$$

Før null setter vi $g(t)=0$. Da er en forsinket kopi $g(t-d)$ automatisk null før $d$. Med andre skiftteorem får vi hele løsningen,

$$
y(t)=3g(t)-4g(t-1)+g(t-4).
$$

### Når er responsen størst?

Tegn kurvene sammen. I `trekant(rampe, t)` gir vi Python selve funksjonen `rampe` og tidspunktene `t`. Bytter vi ut `rampe` med `g`, får vi responsen. Legg merke til tidspunktet for hver topp og hva som skjer med $y$ etter fire sekunder.

```{.pyodide-python}
#| label: laplace-impulse-triangle-response
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-1, 7, 801)
def rampe(x):
    return np.maximum(x, 0)

def g(x):
    z = np.maximum(x, 0)
    return -3/4 + z/2 + np.exp(-z) - np.exp(-2*z)/4

def trekant(svar, tid):
    return 3*svar(tid) - 4*svar(tid-1) + svar(tid-4)

f = trekant(rampe, t)
y = trekant(g, t)
fig, ax = plt.subplots()
ax.plot(t, f, label="Pådrag")
ax.plot(t, y, label="Respons")
ax.set(xlabel="Tid (s)", ylabel="Signal")
ax.legend()
ax.grid()
plt.show()
```

Pådraget har topp ved $t=1$ s. I figuren når responsen sin største verdi, omtrent $0{,}902$ C, først ved $t\approx 2{,}63$ s. Den synker gradvis også etter at pådraget er borte.

I `g` setter vi negative argumenter til null fordi $g(0)=0$. For en funksjon med annen startverdi måtte vi slått den av eksplisitt før start.

### Valgfri kontroll med SymPy

SymPy kan regne med selve uttrykkene. Her kontrollerer vi transformen av pulsen og ber om invers transform av $R_y$. Forenkle svaret for $t>0$ og sammenlign med $g$ ovenfor. Den første kjøringen kan ta litt tid.

```{.pyodide-python}
#| label: laplace-impulse-sympy-check
import sympy as sp

t, s = sp.symbols("t s", real=True)
def r(x):
    return x*sp.Heaviside(x)

f = 3*r(t) - 4*r(t-1) + r(t-4)
F = sp.laplace_transform(f, t, s, noconds=True)
print("F(s) =", sp.expand(F))
Ry = 1/(s**2*(s+1)*(s+2))
g_symbolsk = sp.inverse_laplace_transform(Ry, s, t)
print("g(t) =", sp.expand(g_symbolsk))
```
