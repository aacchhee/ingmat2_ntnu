# Figurer i kodevinduene

Vinduene på én side deler Python-miljø. Gi hver celle en unik, stabil
`#| label:` slik at lagret kode havner i riktig vindu etter redigering.
Forklar hvilke vinduer som må kjøres først når et eksempel gjenbruker data.

## Statiske og interaktive figurer

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 200)
fig, ax = plt.subplots()
ax.plot(x, np.sin(x))
plt.show()
```

CTM viser først et bilde. Når de interaktive knappene vises, kan du
zoome og flytte visningen. Python kjører i samme arbeider som resten av
siden. La CTM velge Matplotlib-motor og håndtere lukking av figurer.

Bruk `fig, (a, b) = plt.subplots(1, 2)` til sammenligninger. For
3D-plott kan du sende `subplot_kw={"projection": "3d"}` til
`plt.subplots`. Tegn på riktig akse og kall `plt.show()` når alt er klart.

## Animasjoner

Behold en referanse til `animation.FuncAnimation` i en variabel som
`ani`. Nettleseren lager en spiller når du kaller `plt.show()`.
I Jupyter med innebygd bildevisning må selve animasjonen vises.
Se eksempelet i [fanen om transport](_includes/pde/at/01-solutions/02-transport.md). Prøv både avspilling
og nedlasting til Jupyter etter endringer.
