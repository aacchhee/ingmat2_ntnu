### En løsning vi kjenner

Vi går tilbake til [staven fra uke 1](pde-01-readings.qmd#initial-boundary). Lengden er 4 cm, begge endene holdes på 20 °C og $\kappa=0{,}25$ cm²/s. Med $k=\pi/4$ og $b=\kappa k^2$ er den nøyaktige løsningen

$$
u(x,t)=20+40e^{-bt}\sin(kx).
$$

Ved $t=0$ kjenner vi derfor alle startverdiene. Vi bruker bare disse og randverdiene når vi regner oss framover med Euler. Først ved slutten av forsøket henter vi fram formelen igjen.

Vi velger $n$ intervaller langs staven og $m$ tidssteg fram til tiden $T$. Da er $h=4/n$ og $\Delta t=T/m$. Legg merke til at `range(1, n)` hopper over begge endene. De ligger fast på 20 °C.

```{.pyodide-python}
#| label: pde-rod-euler-error
import numpy as np
import matplotlib.pyplot as plt

n = 8
m = 16
T = 4
kappa = 0.25
h = 4/n
dt = T/m
r = kappa*dt/h**2
print("r =", r)

x = np.linspace(0, 4, n+1)
k = np.pi/4
u = 20 + 40*np.sin(k*x)
u[0] = u[-1] = 20  # Begge endene får verdien 20
for steg in range(m):
    ny_rad = u.copy()
    for i in range(1, n):
        ny_rad[i] = u[i] + r*(u[i-1]-2*u[i]+u[i+1])
    u = ny_rad

eksakt = 20 + 40*np.exp(-kappa*k**2*T)*np.sin(k*x)
feil = abs(u-eksakt)
print("Største feil i grader:", max(feil))
fig, ax = plt.subplots()
ax.plot(x, eksakt, label="Nøyaktige verdier")
ax.plot(x, u, "o", label="Euler")
ax.set(xlabel="Sted (cm)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```

### Når to kurver ser like ut

`abs(u-eksakt)` finner den absolutte feilen ved hvert gitterpunkt. Vi bruker den største av disse feilene som ett mål for hele staven ved $T=4$ s.

Prøv parene $(n,m)=(8,16)$, $(16,64)$ og $(32,256)$. Hvorfor beholder vi samme $r$? Regn ut forholdet mellom den gamle og den nye feilen for hvert forsøk.

For glatte løsninger og stabile steg kan vi vanligvis vente et feilbidrag av størrelsesorden $\Delta t$ fra Euler og et av størrelsesorden $h^2$ fra differansen i rom. I dette forsøket deler vi begge bidragene omtrent på fire. **Bare** å øke antall tidssteg fjerner ikke feilen i rom. Prøv `n = 8` sammen med `m = 256` og sammenlign. Blir den største feilen mindre?

::: {.reading-step title="Gå i dybden · Når to feil delvis opphever hverandre"}
Den største feilen blir nesten dobbelt så stor. Skriv ut feilen midt på staven, `u[4]-eksakt[4]`, i begge forsøkene. Euler gjør staven litt for kald, mens differansen i rom gjør den litt for varm. Med $r=0{,}25$ opphever de to feilene hverandre delvis. Øker vi bare $m$, blir feilen fra Euler mindre, og den største feilen nærmer seg 0,17 grader. Det er feilen i rom.
:::
