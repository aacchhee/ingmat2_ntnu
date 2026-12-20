### En snarvei til den varige svingningen

Vi ser på stabile systemer med reelle koeffisienter der alle polene til den forkortede, rasjonale overføringsfunksjonen ligger i venstre halvplan, $\operatorname{Re}(s)<0$. Da avtar bidragene fra disse polene. For en sinus med vinkelfrekvens $\omega$ finner vi den varige svingningen ved å sette $s=j\omega$ i $H$.

Det komplekse tallet $H(j\omega)$ har lengde $K=|H(j\omega)|$, **forsterkningen**, og vinkel $\varphi=\arg H(j\omega)$, **faseforskyvningen**. For et sinusformet pådrag med amplitude $A$ får vi

$$
\begin{aligned}
f(t)&=A\sin(\omega t),\\
y_{\mathrm{ss}}(t)&=AK\sin(\omega t+\varphi).
\end{aligned}
$$

Samme regel gjelder for cosinus. Vi kan forstå den ved å skrive sinusen som imaginærdelen av $Ae^{j\omega t}$. Faktoren $H(j\omega)=Ke^{j\varphi}$ endrer lengden og legger til en vinkel. Hvis $K=0$, forsvinner denne frekvensen og vi trenger ingen fase.

### Samme svar som med delbrøker

I eksempelet med $20\sin(2t)$ er $\omega=2$ rad/s. Vi får

$$
H(2j)=\frac1{-2+6j}=\frac{-1-3j}{20}.
$$

Dermed er $K=1/(2\sqrt{10})$ og $\varphi\approx-108{,}4^\circ$. Begge komponentene er negative. Bruk `atan2` med imaginærdelen først for å få riktig kvadrant. Svaret kommer i radianer. I Python gir `math.degrees(math.atan2(-3, -1))` vinkelen i grader når du har importert `math`. Amplituden blir $20K=\sqrt{10}$.

Siden $\cos\varphi=-1/\sqrt{10}$ og $\sin\varphi=-3/\sqrt{10}$, gir addisjonsformelen for sinus

$$
\begin{aligned}
\sqrt{10}\sin(2t+\varphi)
&=\sqrt{10}(\sin(2t)\cos\varphi\\
&\qquad+\cos(2t)\sin\varphi)\\
&=-\sin(2t)-3\cos(2t).
\end{aligned}
$$

### Flere frekvenser samtidig

Prøv nå et annet system, $H(s)=10/(s^2+4s+4)$, med pådrag $2+\sin t-4\cos(2t)$. Konstanten har frekvens null. Regn for hver frekvens for seg og legg sammen.

| $\omega$ | $H(j\omega)$ | $K$ | $\varphi$ |
|:---|:---|:---|:---|
| $0$ | $10/4$ | $5/2$ | $0^\circ$ |
| $1$ | $10/(3+4j)$ | $2$ | $-53{,}13^\circ$ |
| $2$ | $10/(8j)$ | $5/4$ | $-90^\circ$ |

Setter vi $\theta=\arctan(4/3)$, får vi

$$
\begin{aligned}
y_{\mathrm{ss}}(t)&=5+2\sin(t-\theta)-5\cos(2t-\pi/2)\\
&=5+1{,}2\sin t-1{,}6\cos t-5\sin(2t).
\end{aligned}
$$

Følg kurvene fra start. Hvilken av dem tar hensyn til at systemet starter i ro?

```{.pyodide-python}
#| label: laplace-response-sine-steady-state
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

t = np.linspace(0, 10, 1001)
f = 2 + np.sin(t) - 4*np.cos(2*t)
modell = signal.lti([10], [1, 4, 4])
tid, y, _ = signal.lsim(modell, U=f, T=t)
varig_del = 5 + 1.2*np.sin(t) - 1.6*np.cos(t) - 5*np.sin(2*t)
fig, ax = plt.subplots()
ax.plot(tid, y, label="Full respons")
ax.plot(t, varig_del, "--", label="Stasjonær respons")
ax.set(xlabel="Tid (s)", ylabel="Respons")
ax.legend()
ax.grid()
plt.show()
```
