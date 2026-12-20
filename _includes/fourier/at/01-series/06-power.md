### To måter å måle samme effekt på

En spenning $v(t)$ over en motstand $R$ gir effekt $v(t)^2/R$. Hva er gjennomsnittet over en hel periode? For et reelt signal med endelig integral av $v^2$ over én periode setter vi
$$
M=\frac1L\int_0^L v(t)^2\,dt.
$$
Gjennomsnittseffekten er $M/R$. Kvadratroten $\sqrt M$ kalles **effektivverdien** (RMS) til spenningen. En likespenning med denne verdien gir samme effekt. De 230 V i stikkontakten er en effektivverdi.

Vi kan også regne ut $M$ direkte fra koeffisientene med **Parsevals identitet**.

$$
M=\frac{a_0^2}{4}+
\frac12\sum_{n=1}^\infty(a_n^2+b_n^2).
$$

Blandingsleddene har gjennomsnitt null av samme grunn som i fane 1.3. Hver sinus og cosinus i andre potens har gjennomsnitt $1/2$. Konstantleddet står alene.

La $R=1$ ohm, og la spenningen i volt være
$$
v(t)=\cos t-\tfrac13\sin(2t)+\tfrac12\cos(3t).
$$
Gjennomsnittseffekten i watt er $\tfrac12(1+1/9+1/4)=49/72$. Kontroller med jevnt fordelte målinger. Vi utelater endepunktet for å unngå å telle starten to ganger.

```{.pyodide-python}
#| label: fourier-series-average-power
import numpy as np

R = 1
t = np.linspace(0, 2*np.pi, 1000, endpoint=False)
konstant = 0
v = konstant + np.cos(t) - np.sin(2*t)/3 + np.cos(3*t)/2
maalt_effekt = np.mean(v**2)/R
fra_rekken = (konstant**2 + (1 + 1/9 + 1/4)/2)/R
print("Fra målingene:", maalt_effekt, "W")
print("Fra bølgene:", fra_rekken, "W")
```

Sett `konstant = 2` for å legge 2 volt til hele signalet. Konstantleddet er $a_0/2$. Hvor mye øker effekten når vi legger til kvadratet av dette leddet? Regn først og sammenlign så de to utskriftene.
