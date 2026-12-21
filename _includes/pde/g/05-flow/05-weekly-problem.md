### Strømmen snur

I et 10 m langt rør strømmer vannet nå mot venstre med $c=-1{,}5$ m/s. Ved start er fargestyrken 1 ved 8 m. Den avtar lineært til 0 ved 7 og 9 m og er null ellers. Det strømmer inn klart vann. En måler ved 5 m skal varsle når fargestyrken kommer over 0,7.

1. Bruk karakteristikker til å beregne når toppen kommer til måleren. Finn også tidsintervallet der den nøyaktige løsningen er over grensen.
2. Velg innløp og riktig nabo. Skriv opp formelen for ett steg på papir. Forklar hvorfor `nu` i koden er positiv selv om hastigheten er negativ.
3. Koden registrerer verdiene, men mangler selve transporten. Fyll inn innløpsverdien og en løkke for de andre punktene. La vannet passere fritt ut av røret.
4. Bruk 20 intervaller langs røret og sammenlign 24 og 12 tidssteg over 4 s. Varsler måleren i begge forsøkene? Prøv så 40 intervaller og 48 steg. Sammenlign forsøk med samme couranttall og forklar hva dette betyr for en som skal stole på varselet.

Her er `u` en NumPy-tabell, ikke en liste som i fane 5.3. Begge endepunktene er med. Når antall intervaller `n` er et partall, ligger måleren i midten, på plass `n//2`.

```{.pyodide-python}
#| label: pde-flow-sensor-alarm
#| task: "Transport mot venstre med c=-1,5 m/s i et 10 m langt rør. Ved start er fargestyrken 1 ved 8 m. Den avtar lineært til 0 ved 7 og 9 m og er null ellers. Implementer oppstrømsmetoden med rent vann inn og vurder en alarmgrense på 0,7 ved 5 m. Sammenlign med karakteristikker."
#| feedback-policy: pde-investigation
import numpy as np
import matplotlib.pyplot as plt

n = 20
m = 24
c = -1.5
h = 10/n
dt = 4/m
nu = abs(c)*dt/h
x = np.linspace(0, 10, n+1)
u = np.maximum(0, 1-abs(x-8))
maaler = n//2
verdier = [u[maaler]]
for steg in range(m):
    ny = u.copy()
    # Sett innløpsverdien og oppdater resten av punktene
    u = ny
    verdier.append(u[maaler])

t = np.linspace(0, 4, m+1)
print("Couranttall:", nu, "Høyeste måling:", max(verdier))
fig, ax = plt.subplots()
ax.plot(t, verdier, "o-")
ax.axhline(0.7, color="red", linestyle="--")
ax.set(xlabel="Tid (s)", ylabel="Fargestyrke ved 5 m")
plt.show()
```
