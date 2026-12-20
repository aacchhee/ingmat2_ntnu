### Behold andregradsfaktoren

Hvordan kjenner vi igjen en svingning i en brøk? Se på

$$
F(s)=\frac{s^2+12s+26}{s(s^2+4s+13)}.
$$

Siden $s^2+4s+13=(s+2)^2+3^2$, er polene $0$ og $-2\pm 3j$. Vi kan holde regningen reell ved å bruke en lineær teller over andregradsfaktoren.

$$
F(s)=\frac As+\frac{Bs+C}{s^2+4s+13}.
$$

Gang med fellesnevneren. Konstantleddet gir $13A=26$, leddet med $s^2$ gir $A+B=1$ og leddet med $s$ gir $4A+C=12$. Da er $A=2$, $B=-1$ og $C=4$. Skriv $-s+4=-(s+2)+6$. Med $D=(s+2)^2+3^2$ får vi

$$
\begin{aligned}
F(s)&=\frac2s-\frac{s+2}D+2\frac3D,\\
f(t)&=2+e^{-2t}\bigl(-\cos(3t)+2\sin(3t)\bigr).
\end{aligned}
$$

Realdelen $-2$ bestemmer hvor raskt svingningen avtar. Tallet 3 gir vinkelfrekvensen.

### To andre veier til samme kurve

Vi kan også foreslå formen på svaret direkte fra polene. Vi setter

$$
f(t)=a+e^{-2t}\bigl(b\cos(3t)+c\sin(3t)\bigr).
$$

Da er

$$
F(s)=\frac as+\frac{b(s+2)+3c}{D}.
$$

Sammenlign tellerne etter å ha ganget med $sD$. Ligningene $a+b=1$, $4a+2b+3c=12$ og $13a=26$ gir $(a,b,c)=(2,-1,2)$.

En tredje mulighet er å bruke de to komplekse polene hver for seg. La $z=-2+3j$ og $B_1=-1/2-j$. En strek over et tall betyr komplekskonjugering, altså å snu fortegnet på imaginærdelen. Da blir

$$
\begin{aligned}
F(s)&=\frac2s+\frac{B_1}{s-z}+\frac{\overline{B_1}}{s-\bar z},\\
f(t)&=2+B_1 e^{zt}+\overline{B_1}e^{\bar zt}.
\end{aligned}
$$

Hvordan fikk vi $B_1$? Her er $D=(s-z)(s-\bar z)$. Gang leddet $(-s+4)/D$ med $s-z$ og sett $s=z$ etter forkorting. Da får vi $B_1=(-z+4)/(z-\bar z)$. I $f(t)$ er de to siste leddene konjugerte for reell tid $t$. Når vi legger dem sammen, forsvinner imaginærdelene. Prøv å sammenligne de to uttrykkene i Python. Der skrives den imaginære enheten som `1j`.

`t[::20]` velger hvert tjuende tidspunkt fra det første. Vi velger de samme plassene i `par.real` for å tegne punktene oppå kurven.

```{.pyodide-python}
#| label: laplace-inverse-complex-poles
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 4, 401)
z = -2 + 3j
B = -0.5 - 1j
komplekst_ledd = B*np.exp(z*t)
par = 2 + komplekst_ledd + np.conj(komplekst_ledd)
reell = 2 + np.exp(-2*t)*(-np.cos(3*t)+2*np.sin(3*t))
print("Største avvik:", np.max(np.abs(par-reell)))
fig, ax = plt.subplots()
ax.plot(t, reell, label="Sinus og cosinus")
ax.plot(t[::20], par.real[::20], "o", label="Konjugert par")
ax.set(xlabel="Tid (s)", ylabel="f(t)")
ax.legend()
plt.show()
```
