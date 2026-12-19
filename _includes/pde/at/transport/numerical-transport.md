### Lax–Friedrichs-metoden for transport

Vi bruker **Lax–Friedrichs-metoden** til å tilnærme løsningen i de indre punktene. Vi lar $k$ være tidssteget og $h$ romsteget. Da er oppdateringen

$$
u^{i+1}_j = \frac{1}{2}(u^i_{j+1} + u^i_{j-1}) - \frac{ak}{2h}(u^i_{j+1}-u^i_{j-1}).
$$

Indeksen $i$ angir tid og $j$ posisjon. Tallet $u_j^i$ er en tilnærming til funksjonsverdien, altså $u_j^i\approx u(x_j,t_i)$. Fra startprofilen kjenner vi $u^0_j$ for alle $j$. Formelen gir verdiene i de indre punktene ett tidssteg senere.

For stabilitet krever vi $|r|\leq 1$, der $r=ak/h$. Da er den nye verdien et vektet gjennomsnitt med vektene $(1+r)/2$ for venstre nabo og $(1-r)/2$ for høyre nabo. Hva skjer når $r=1$?

**Hva skjer ved endene?** I dette forsøket er intervallet $[-1,1]$, hastigheten $a=1$ og startprofilen $\sin(\pi x)$. På venstre side kommer signalet $\sin(\pi t)$ inn. Til høyre går signalet ut. Der bruker vi en ensidig differanse med verdien fra nærmeste punkt til venstre.

For eksempel kommer verdien ved $x=1$ og $t=0{,}5$ fra $x=0{,}5$ ved start. Den eksakte verdien er dermed 1. En påtvunget nullverdi ville gitt et kunstig fall helt til høyre. Lax–Friedrichs glatter ut bølgen, så den beregnede høyden kan være lavere enn 1.

Koden under er laget for innstrømning fra venstre. Derfor krever vi $0<r\leq 1$ her. Hvis hastigheten er negativ, må innstrømning og utstrømning bytte side.

Kjør kodevinduene ovenfra og ned. Først definerer vi ett tidssteg. Så lager vi rutenettet og beregner løsningen for alle tidspunktene. Til slutt viser vi en animasjon.

```{pyodide-python}
#| label: pde-at-transport-lax-friedrichs
import numpy as np

# Funksjon som gjennomfører ett tidssteg med Lax–Friedrichs-metoden
# a  : hastighet fra transportlikningen
# fa : randbetingelse på venstre side (funksjon av tid)
# ui : funksjonsverdier ved nåværende tidspunkt
# h  : steglengde i rom
# k  : steglengde i tid
# t  : tidspunktet vi beregner verdiene for
# returnerer:
# unext : funksjonsverdier ved neste tidspunkt
def laxfrid(a, fa, ui, h, k, t):
    if h <= 0 or k <= 0:
        raise ValueError("Velg positive steg i rom og tid.")
    r = a*k/h
    # Ta høyde for avrunding når r er 1.
    if not 0 < r <= 1 + 1e-12:
        raise ValueError("Velg positiv hastighet og et tidssteg som gir 0 < a*k/h <= 1.")
    r = min(r, 1)
    n = ui.size
    unext = np.zeros(n)

    # indre punkter
    for j in range(1, n-1):
        unext[j] = (
            0.5 * (ui[j+1] + ui[j-1])
            - (r / 2) * (ui[j+1] - ui[j-1])
        )

    # randbetingelser
    unext[0]  = fa(t)
    # Utstrømning mot høyre. Bruk en bakoverdifferanse i rom.
    unext[-1] = ui[-1] - r*(ui[-1] - ui[-2])

    return unext
```

Her blir `u` en tabell med `n` tidspunkter og `m` posisjoner. `range(1, n)` gir indeksene 1 til og med `n-1`. Første gang gjennom løkken bruker vi rad 0 til å beregne rad 1.

```{pyodide-python}
#| label: pde-at-transport-numerical-solution
# Kjør først vinduet der laxfrid er definert.
import numpy as np

# randbetingelse på venstre side
def fa(t):
    return np.sin(np.pi * t)

# parametre
hastighet = 1

# vi setter opp rutenettet
T = 1
n = 201          # antall tidspunkter
xmin = -1
xmax = 1
m = 321          # antall rompunkter

# verdier for tid og rom
t = np.linspace(0, T, n)
x = np.linspace(xmin, xmax, m)

# steglengder
k = T / (n - 1)
h = (xmax - xmin) / (m - 1)

# initialiserer løsningen
u = np.zeros((n, m))

# initialbetingelse
u[0, :] = np.sin(np.pi * x)

# vi kjører Lax–Friedrichs-metoden i tid
for i in range(1, n):
    u[i, :] = laxfrid(hastighet, fa, u[i-1, :], h, k, t[i])

print("Ved høyre ende når t = 0,5:", u[n//2, -1])
```

Hvor høy er bølgen ved høyre ende når $t=0{,}5$? Se først på utskriften og animasjonen med `n = 201`. Indeksen `n//2` velger den midterste raden i tid, og `-1` velger siste kolonne. Velg så `n = 161` i vinduet over og kjør de to siste vinduene på nytt. Da er $r=1$, så hvert steg kopierer verdien fra venstre nabo. Hvilken forskjell venter du ved toppen?

```{pyodide-python}
#| label: pde-at-transport-numerical-animation
# Kjør først tidsløkken som beregner u.
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# vi lager én figur for animasjonen
fig, ax = plt.subplots(figsize=(6, 4))

# faste aksegrenser
ax.set_xlim(x[0], x[-1])
ax.set_ylim(np.min(u) - 0.08, np.max(u) + 0.08)
ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")
ax.set_title("Lax–Friedrichs, utstrømning mot høyre", loc="left")
tid = ax.set_title("", loc="right")

# initialplott, for tid t = 0
line, = ax.plot(x, u[0, :], color="blue")

# oppdater plottet for senere tider t_i
def animate(i):
    line.set_ydata(u[i, :])
    tid.set_text(f"t = {t[i]:.3f}")
    return line, tid

# animasjon
# interval bestemmer hvor fort det vises
# frames angir hvor mange tider t_i som inngår
ani = animation.FuncAnimation(
    fig,
    animate,
    frames=t.size,
    interval=50,
    blit=False
)

# Vis animasjonen i både Jupyter og nettleseren.
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```
