### Hvilket materiale kjøles raskt nok?

Vi har tre 4 cm lange staver med samme temperaturprofil ved start. Materialene har $\kappa$ lik 0,10, 0,25 og 0,40 cm²/s. Begge ender holdes på 20 °C. Etter 8 sekunder skal ingen del av staven være varmere enn 32 °C. Startprofilen er $20+40\sin(\pi x/4)$ på intervallet $0\le x\le 4$.

1. Bruk åtte like lange intervaller. Finn det minste hele antallet tidssteg som oppfyller stabilitetskravet for **alle tre** materialene. Velg deretter et passende antall steg.
2. Startkoden lar temperaturen stå stille. Erstatt linjen i den innerste løkken med Eulers metode. Finn den høyeste temperaturen for hvert materiale etter 8 sekunder.
3. Gjenta med dobbelt så mange intervaller og et nytt valg av tidssteg. Sammenlign med den nøyaktige temperaturen i midten. For hvilket materiale er det viktigst å vite hvor stor feilen er?
4. Begrunn anbefalingen din med både temperaturer og et anslag for feilen. Hvorfor er det utilstrekkelig å vise at programmet kjører uten feilmelding?

```{pyodide-python}
#| label: rod-g-oppgave
#| task: "Sammenlign tre 4 cm lange staver med kappa 0,10, 0,25 og 0,40 cm²/s og u(x,0)=20+40 sin(pi x/4). Begge ender er 20 grader. Velg stabile steg, implementer Euler og vurder kravet maks 32 grader ved 8 s."
#| feedback-policy: basic-python
import numpy as np

kappa = 0.10
n = 8
m = 32
h = 4/n
dt = 8/m
r = kappa*dt/h**2
print("r =", r)

x = np.linspace(0, 4, n+1)
u = 20 + 40*np.sin(np.pi*x/4)
u[0] = u[-1] = 20
for steg in range(m):
    ny_rad = u.copy()
    for i in range(1, n):
        ny_rad[i] = u[i]  # Legg til endringen i temperatur
    u = ny_rad

print("Høyeste temperatur:", max(u))
```
