### Hvor mye har vi samlet opp?

La $q(t)=\int_0^t f(\tau)\,d\tau$. Sett $Q=\mathcal L\{q\}$. Vi har $q(0)=0$ og $q'=f$ der $f$ er kontinuerlig. For $\operatorname{Re}(s)>0$ der $F$ finnes, gir derivasjonsregelen $sQ(s)=F(s)$ på de vanlige betingelsene for transformen. Dermed er

$$
\mathcal L\left\{\int_0^t f(\tau)\,d\tau\right\}
=\frac{F(s)}{s}.
$$

Går målingen lenger tilbake, kan det allerede være samlet opp en mengde $q_0=\int_{-\infty}^{0^-} f(\tau)\,d\tau$. Når dette integralet finnes, får vi for vanlige signaler

$$
\mathcal L\left\{\int_{-\infty}^{t} f(\tau)\,d\tau\right\}
=\frac{q_0}{s}+\frac{F(s)}{s}.
$$

### En motstand og en kondensator i serie

Strøm inn på den positive platen øker ladningen. Kapasitansen $C$ forteller hvor mye ladning som trengs per volt. Kondensatorspenningen er derfor

$$
v_C(t)=v_C(0)+\frac1C\int_0^t i(\tau)\,d\tau.
$$

Legg til spenningsfallet $Ri(t)$ i motstanden for å få kildespenningen. Transformasjonen gir

$$
V(s)=\left(R+\frac{1}{sC}\right)I(s)+\frac{v_C(0)}s.
$$

Vi kjenner igjen kondensatorens impedans $Z_C=1/(sC)$. Startspenningen kommer med som en ekstra spenningskilde i serie. Når startspenningen er positiv, går vi fra pluss til minus i strømmens retning. For en uladet kondensator forsvinner det siste leddet.

### Før du regner videre

La en konstant kilde på $5$ V lade en kondensator gjennom en motstand på $2$ ohm. Hvor stor er startstrømmen dersom kondensatoren allerede holder $3$ V? Regn først på spenningsfallet i motstanden. Undersøk så hva som skjer hvis startspenningen er større enn kildespenningen.

```{.pyodide-python}
#| label: laplace-rules-capacitor-charging
import numpy as np
import matplotlib.pyplot as plt

R, C = 2, 0.5
kilde, start = 5, 3
t = np.linspace(0, 5, 301)
v = kilde + (start-kilde)*np.exp(-t/(R*C))
i = (kilde-v)/R
print("Startstrøm i ampere:", i[0])
fig, ax = plt.subplots()
ax.plot(t, v, label="Spenning (V)")
ax.plot(t, i, label="Strøm (A)")
ax.set_xlabel("Tid (s)")
ax.legend()
ax.grid()
plt.show()
```

Koden bruker $v_C(t)=5+(v_C(0)-5)e^{-t/(RC)}$ med $C=0{,}5$ F, så $RC=1$ s. Verdiene er valgt for å gi enkle tall. Med $R=2\,\mathrm k\Omega$ og $C=0{,}5\,\mu\mathrm F$ får vi de samme kurvene, men med tiden i millisekunder og strømmen i milliampere. Du kan kontrollere uttrykket ved å sette inn $i=Cv_C'$ i $5=Ri+v_C$. I neste kapittel finner vi slike tidsfunksjoner direkte fra brøkene i $s$.
