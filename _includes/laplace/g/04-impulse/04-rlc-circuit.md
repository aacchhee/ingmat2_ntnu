### Hvilken spenning får vi over kondensatoren?

En kilde på 10 V kobles inn ved $t=0$. Før innkoblingen er strømmen i spolen og spenningen over kondensatoren null. Motstandene har $R_1=R_2=1\,\Omega$, induktansen er $L=1$ H og kapasitansen $C=1$ F. Verdiene er valgt for å gi enkle tall. Med $R_1=R_2=1\,\mathrm k\Omega$, $L=1$ H og $C=1\,\mu\mathrm F$ får vi de samme kurvene, men med tiden i millisekunder og strømmen i milliampere.

![](/_includes/laplace/g/04-impulse/rlc-circuit.svg){fig-alt="Kilde på 10 volt i serie med R1 og L, deretter R2 og C i parallell. Spenningen måles fra toppen av C til returledningen." width=527}

Kildespenningen har transform $V(s)=10/s$. I serie legger vi sammen impedansene. For parallellkoblingen legger vi sammen de omvendte impedansene.

$$
\begin{aligned}
Z_1&=R_1+sL=1+s,\\
1/Z_p&=1/R_2+sC=1+s,\\
Z_p&=1/(1+s).
\end{aligned}
$$

Samme strøm går gjennom $Z_1$ og den samlede parallellkoblingen. **Spenningsdeling** gir derfor kondensatorspenningen

$$
\begin{aligned}
V_C(s)&=\frac{Z_p}{Z_1+Z_p}\frac{10}s\\
&=\frac{10}{s(s^2+2s+2)}\\
&=\frac5s-\frac{5(s+1)+5}{(s+1)^2+1}.
\end{aligned}
$$

Les av tabellen. For $t\geq 0$ får vi to likeverdige måter å skrive svaret på.

$$
\begin{aligned}
v_C(t)&=5-5e^{-t}(\cos t+\sin t)\\
&=5-5\sqrt{2}\,e^{-t}\cos(t-\pi/4).
\end{aligned}
$$

Ved $t=0$ gir begge null. Etter lang tid deler de to like motstandene spenningen likt, så vi venter 5 V.

### Når er strømmen størst?

Velg strømretningen inn på den positive platen. Da er $i_C=Cv_C'$. Med $C=1$ og null startspenning blir

$$
\begin{aligned}
I_C(s)&=sV_C(s)=\frac{10}{(s+1)^2+1},\\
i_C(t)&=10e^{-t}\sin t.
\end{aligned}
$$

[**Når slutter spenningen å stige?**]{#strom-og-spenning} I den første figuren ser du spenningen over tid. I den andre er den vannrette aksen spenningen og den loddrette aksen strømmen. Punktene viser samme tidspunkt. Sammenlign $t=\pi/4$ og $t=\pi$. Hva skjer med spenningen mens strømmen avtar og fortsatt er positiv?

{{< include /_includes/laplace/g/04-impulse/circuit.html >}}

Spenningen har sin første topp når strømmen skifter fortegn ved $t=\pi$. Strømmen selv har topp når $\cos t-\sin t$ først blir null, ved $t=\pi/4$. Senere topper er mindre på grunn av faktoren $e^{-t}$. Toppverdiene er omtrent $5{,}22$ V og $3{,}22$ A.

Her er $3{,}22$ A bare strømmen inn i kondensatoren. Strømmen fra kilden går gjennom spolen og kan derfor ikke hoppe. Den starter på null, stiger til omtrent $6{,}04$ A ved $t=\pi/2$ og nærmer seg deretter $10/(R_1+R_2)=5$ A. Spenningen $v_C$ kan heller ikke hoppe, så ved start får verken $R_2$ eller kondensatoren strøm.

Tegn først de to formlene mot tid. Finn punktet der strømmen går fra positiv til negativ. Hvor på spenningskurven er du da?

```{pyodide-python}
#| label: laplace-impulse-circuit-curves
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 8, 801)
v = 5 - 5*np.exp(-t)*(np.cos(t)+np.sin(t))
i = 10*np.exp(-t)*np.sin(t)
fig, ax = plt.subplots()
ax.plot(t, v, label="Spenning (V)")
ax.plot(t, i, label="Strøm (A)")
ax.set_xlabel("Tid (s)")
ax.legend()
ax.grid()
plt.show()
```

### Valgfri kontroll med SciPy

`signal.step` ganger selv med transformen $1/s$ av et enhetssprang. Vi gir derfor SciPy $sV_C=10/(s^2+2s+2)$ og $sI_C=10s/(s^2+2s+2)$. Slik blir kildens faktor 10 med én gang, og telleren $10s+0$ skrives `[10, 0]`. Listene gir koeffisientene fra høyeste potens til konstantledd.

Kjør hele vinduet som det står. `tid, svar` tar imot tidspunktene og de beregnede verdiene. `:.2f` skriver et tall med to desimaler. `ax.plot` gir en liste med én linje, og `linje, =` henter den ut slik at punktene kan få samme farge. `[::40]` velger hvert førtiende punkt fra det første. Prøv så med 81 tidspunkter i stedet for 801. Hvorfor blir tidene for toppene litt annerledes?

```{pyodide-python}
#| label: laplace-impulse-capacitor-response
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

t = np.linspace(0, 8, 801)
v = 5 - 5*np.exp(-t)*(np.cos(t)+np.sin(t))
i = 10*np.exp(-t)*np.sin(t)
fig, ax = plt.subplots()
for teller, formel, navn in [([10], v, "Spenning (V)"), ([10, 0], i, "Strøm (A)")]:
    system = signal.lti(teller, [1, 2, 2])
    tid, svar = signal.step(system, T=t)
    k = np.argmax(svar)
    print(f"{navn}: {svar[k]:.2f} ved {tid[k]:.2f} s")
    print("Største avvik fra formelen:", np.max(np.abs(svar-formel)))
    linje, = ax.plot(t, formel, label=navn)
    ax.plot(tid[::40], svar[::40], "o", color=linje.get_color())
ax.set_xlabel("Tid (s)")
ax.legend()
ax.grid()
plt.show()
```

Linjene viser formlene og punktene viser beregningen i SciPy. I neste kapittel ser vi nærmere på hva `signal.step` beregner.
