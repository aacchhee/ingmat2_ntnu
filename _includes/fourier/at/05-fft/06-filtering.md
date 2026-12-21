### Sett utvalgte bidrag til null

Et **lavpassfilter** slipper gjennom lave frekvenser. Et **høypassfilter** slipper gjennom høye. I dette forsøket setter vi alle bidrag på feil side av grensen til null. Grensen kalles avskjæringsfrekvensen.

Vi bruker `abs(hz)` slik at vi alltid behandler de to toppene fra én tone likt. Hvis bare den ene forsvinner, kan inversen bli kompleks. Før du kjører, bestem hvilken av knappene i fane 5.5 som svarer til hver av de to kurvene.

```{.pyodide-python}
#| label: fourier-fft-low-pass-filter
import numpy as np
import matplotlib.pyplot as plt

rate = 8000
t = np.arange(rate)/rate
lyd = np.sin(2*np.pi*440*t) + 0.5*np.sin(2*np.pi*1200*t)
hz = np.fft.fftfreq(len(lyd), d=1/rate)
F = np.fft.fft(lyd)

lav = F.copy()
lav[abs(hz) > 800] = 0
hoy = F.copy()
hoy[abs(hz) < 600] = 0

dyp = np.fft.ifft(lav).real
lys = np.fft.ifft(hoy).real
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(t[:80], dyp[:80], label="Lavpass")
ax.plot(t[:80], lys[:80], label="Høypass")
ax.set(xlabel="Tid (s)", ylabel="Utslag")
ax.legend()
plt.show()
print("Største avvik etter summering:", max(abs(lyd-dyp-lys)))
```

Lavpass med grense 800 Hz beholder 440 Hz. Høypass med grense 600 Hz beholder 1200 Hz. `abs(hz) > 800` gir en tabell med `True` eller `False` for hver frekvens. Linjen `lav[abs(hz) > 800] = 0` setter bare plassene med `True` til null. `F.copy()` gir hvert filter sin egen kopi av `F`. Uten `copy()` er `lav`, `hoy` og `F` samme tabell, og begge kurvene blir null. `.real` henter realdelen etter at vi har behandlet frekvensene symmetrisk.

Her får vi tilbake signalet når vi legger sammen svarene, opp til avrunding. Men hva om vi legger til en tone på 700 Hz? Begge filtrene slipper den gjennom. Summen vil da telle den to ganger.

### Prøv med et eget opptak i Jupyter

Har du en endimensjonal liste med lydprøver lagret som en NumPy-fil, kan du bruke `lyd = np.load("lyd.npy")` i en lokal notatbok. Sett `rate` til prøvingsraten for opptaket og lag tidsaksen med `t = np.arange(len(lyd))/rate`. Bruk `from IPython.display import Audio` og deretter `Audio(dyp, rate=rate)` for å høre resultatet etter filtrering. Kjør én avspilling om gangen. Selve frekvensberegningen er den samme som her.
