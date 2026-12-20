### Ett sekund med lyd

Vi lager selv 8000 prøver på ett sekund. Da er nyquistfrekvensen 4000 Hz, godt over tonene på 440 og 1200 Hz. Den høye tonen har halvparten så stor amplitude som den lave. Lytt gjerne på lavt volum. Knappene spiller de faste eksemplene, også før Python er klar.

{{< include /_includes/fourier/at/05-fft/tones.html >}}

Ved halv fart bruker vi de samme prøvene over to sekunder. Tonene blir 220 og 600 Hz. Her endrer vi farten ved avspilling. Å gjøre et nytt opptak med lavere prøvingsrate er et annet forsøk.

### Tegn både signalet og spekteret

```{.pyodide-python}
#| label: fourier-fft-tone-spectrum
import numpy as np
import matplotlib.pyplot as plt

rate = 8000
t = np.arange(rate)/rate
lyd = np.sin(2*np.pi*440*t) + 0.5*np.sin(2*np.pi*1200*t)
F = np.fft.fft(lyd)
hz = np.fft.fftfreq(len(lyd), d=1/rate)

fig, (tid, spekter) = plt.subplots(2, 1, figsize=(6, 5))
tid.plot(t[:80], lyd[:80])
tid.set(xlabel="Tid (s)", ylabel="Utslag")
spekter.plot(hz, abs(F)/len(lyd), ".")
spekter.set(xlim=(-1600, 1600), xlabel="Frekvens (Hz)", ylabel="Amplitude")
fig.tight_layout()
plt.show()
```

Øverst ser vi bare de første 80 prøvene. Nederst bruker vi alle 8000. Vi har delt på $N$ for å sammenligne med koeffisientene i en kompleks fourierrekke. Hver sinus gir to topper. Ved $\pm440$ Hz er høyden $0{,}5$ og ved $\pm1200$ Hz er den $0{,}25$. Hvorfor får hver topp bare halve amplituden?

Her går det et helt antall svingninger i opptaket. Prøv nå 440,5 Hz. Bytt `440` med `440.5` i koden og sett `xlim=(435, 446)`. Husk desimalpunktum i Python. Hva ser du ved 440 og 441 Hz?

Med ett sekunds måletid ligger 440,5 Hz midt mellom to punkter i DFT-en. Tonen fullfører en halv ekstra svingning, og utslaget fordeles over flere frekvenser. Dette kalles **spektrallekkasje**.

Bruk igjen `440`, bytt `1200` med `4800` og sett `xlim=(-4000, 4000)`. Toppene fra den høye tonen havner ved $\pm3200$ Hz. Ved prøvetidene gir 4800 Hz og $4800-8000=-3200$ Hz de samme verdiene. Dette er aliasing som i [fane 5.1](#sampling).

Telefonsamtaler har lenge brukt 8000 prøver per sekund. Øret hører opp til om lag 20 000 Hz. Derfor bruker CD-er 44 100 prøver per sekund. Da er nyquistfrekvensen 22 050 Hz.
