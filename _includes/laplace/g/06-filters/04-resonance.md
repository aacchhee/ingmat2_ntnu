### Når vi treffer egenfrekvensen

For $\zeta>0$ kan vi sette $s=j\omega_0$ i standardformen. De to reelle leddene i nevneren opphever hverandre. Da blir $H(j\omega_0)=j/(2\zeta)$. Liten demping kan altså gi stor amplitude ved denne frekvensen.

Hva om vi setter $\zeta=0$ helt nøyaktig? I kretsen svarer det til å fjerne grenen med motstanden, altså la $R$ gå mot uendelig med $L$ og $C$ faste. Med $R=0$ ville vi kortsluttet utgangen. Uten motstandsgrenen ligger polene ved $\pm j\omega_0$. Systemet oppfyller ikke lenger stabilitetskravet for snarveien i [kapittel 5](laplace-05-response.qmd#gain-phase). Vi må finne hele responsen.

La inngangen være $x(t)=A\sin(\omega_0t)$ fra $t=0$ og la systemet starte i ro. Det betyr null strøm i spolen og null spenning over kondensatoren ved $0^-$. Utgangsspenningen kan likevel begynne å endre seg umiddelbart. Da blir

$$
\begin{aligned}
H(s)&=\frac{s^2}{s^2+\omega_0^2},\\
X(s)&=\frac{A\omega_0}{s^2+\omega_0^2},\\
Y(s)&=\frac{A\omega_0s^2}{(s^2+\omega_0^2)^2}.
\end{aligned}
$$

### Hvorfor vokser utslaget?

Husk at $1/(s+a)^2$ gir $te^{-at}$. Her har vi to gjentatte komplekse poler. For å lese av tabellen skriver vi $2s^2=(s^2+\omega_0^2)+(s^2-\omega_0^2)$. Da får vi

$$
Y(s)=\frac A2\left(
\frac{\omega_0}{s^2+\omega_0^2}
+\omega_0\frac{s^2-\omega_0^2}{(s^2+\omega_0^2)^2}
\right).
$$

Den siste brøken inneholder transformen av $t\cos(\omega_0t)$. Dermed er

$$
y(t)=\frac A2\bigl(\sin(\omega_0t)+\omega_0t\cos(\omega_0t)\bigr).
$$

Deriverer du uttrykket, får du $y'(0^+)=A\omega_0$. Ved hvert helt antall perioder $t=2\pi n/\omega_0$ er inngangen null, mens utgangen er $A\pi n$. Denne veksten er et eksempel på **resonans**. Inngangen dytter i takt med kretsens egen svingning, så kretsen får mer energi for hver periode. Uten motstand går ingen energi tapt, og utslaget vokser. Med liten, positiv demping avtar transienten etter hvert. Til slutt tar motstanden ut like mye energi per periode som inngangen tilfører, og amplituden nærmer seg $|H(j\omega_0)|A=A/(2\zeta)$.

### Sammenlign med og uten demping

Her velger vi $\omega_0=2$ rad/s for å se periodene tydelig. Med $A=1$ og $\zeta=0{,}1$ nærmer den dempede kurven seg amplituden 5. Prøv å endre `demping` fra `0.1` til `0.02`. Øk også antallet perioder. Hvor lenge ser kurvene med og uten demping nesten like ut?

```{.pyodide-python}
#| label: laplace-filters-resonance-damping
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

A, w0 = 1, 2
demping, perioder = 0.1, 6
t = np.linspace(0, perioder*2*np.pi/w0, 400*perioder+1)
x = A*np.sin(w0*t)
uten = A/2*(np.sin(w0*t) + w0*t*np.cos(w0*t))
system = signal.lti([1, 0, 0], [1, 2*demping*w0, w0**2])
tid, y, _ = signal.lsim(system, U=x, T=t)
fig, ax = plt.subplots()
ax.plot(t, uten, label="Uten demping")
ax.plot(tid, y, label=f"Relativ demping {demping}")
ax.plot(t[::400], uten[::400], "o", label="Hele perioder uten demping")
ax.plot(t, x, ":", label="Inngang")
ax.set(xlabel="Tid (s)", ylabel="Spenning (V)")
ax.legend()
ax.grid()
plt.show()
```

Vi vet nå hva filteret gjør med én sinus. Hvordan kan vi dele en sammensatt tone i slike svingninger? Det er utgangspunktet for fourierrekker.
