### To forslag til samme forsøk

Vi dobler lengden på staven til 8 cm. Materialet er det samme, $\kappa=0{,}25$ cm²/s. Endene holdes på 20 °C, og ved start er temperaturen $20+40\sin(\pi x/8)$. To ingeniører er enige om formen

$$
u(x,t)=20+40e^{-bt}\sin(kx).
$$

Her er $k=\pi/8$. Den ene foreslår $b=\pi^2/64$, den andre $b=\pi^2/256$. Tallene for $b$ er gitt i s⁻¹.

1. Vis at begge forslagene oppfyller start- og randbetingelsene. Regn ut $u_t$ og $u_{xx}$ og avgjør hvilket forslag som oppfyller varmeligningen.
2. Tegn temperaturen **i midten som funksjon av tiden** for begge forslagene på samme akser. Startkoden viser det ene. Merk kurvene, og les av når midten når 40 °C.
3. En kollega har bare målt temperaturen ved endene. Kan disse målingene skille forslagene? Foreslå et sted og et tidspunkt for en bedre måling og begrunn valget med tall.
4. Hvordan endres halveringstiden når lengden dobles? Forklar sammenhengen med den andrederiverte.

```{.pyodide-python}
#| label: pde-readings-compare-decay-rates
#| task: "En 8 cm lang stav har κ = 0,25 cm²/s og begge ender på 20 °C. Sammenlign b=pi²/64 og pi²/256 i u=20+40 exp(-bt) sin(pi x/8). Bruk ligning, start- og randdata og foreslå en måling som skiller modellene."
#| feedback-policy: pde-investigation
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 30, 151)
x = 4
b = np.pi**2/64
u = 20 + 40*np.exp(-b*t)*np.sin(np.pi*x/8)
fig, ax = plt.subplots()
ax.plot(t, u, label="Forslag 1")
ax.set(xlabel="Tid (s)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```
