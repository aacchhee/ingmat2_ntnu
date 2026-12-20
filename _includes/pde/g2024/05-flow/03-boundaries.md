### Velg riktig ende

For $c>0$ strømmer vannet inn fra venstre. Vi må vite hvilken farge vannet har der. Ved $c<0$ er det høyre ende som er innløp. I begge tilfeller kommer informasjonen til et punkt fra siden vannet kommer fra.

Vi regner først med $c=2$ m/s, avstand $h=0{,}5$ m og tidssteg $\Delta t=0{,}25$ s. Vannet flytter seg akkurat ett målepunkt per steg fordi $c\Delta t=h$. Da kan vi beregne neste rad med verdier ved å kopiere fra venstre nabo. Ingen blanding er nødvendig.

### Se flekken passere utløpet

`[i/2 for i in range(21)]` lager en vanlig Python-liste med posisjoner fra 0 til 10 m i steg på 0,5 m. Listen `u` gir én fargestyrke for hver posisjon, fra venstre mot høyre. `u[:-1]` betyr alle verdiene unntatt den siste, og `u[1:]` betyr alle unntatt den første. Med `+` setter vi to lister etter hverandre. Slik legger vi til en verdi for det nye vannet helt til venstre. Prøv å endre `inn = 0` til `inn = 0.3`.

```{.pyodide-python}
#| label: pde-flow-outlet-animation
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = [i/2 for i in range(21)]
u = [max(0, 1-abs(sted-2)) for sted in x]
dt = 0.25
inn = 0
bilder = [u]
for steg in range(20):
    u = [inn] + u[:-1]
    bilder.append(u)

# Tegn kurvene på samme akser gjennom hele forsøket
fig, ax = plt.subplots(figsize=(6, 3))
linje, = ax.plot(x, bilder[0])
ax.set(xlabel="Sted (m)", ylabel="Fargestyrke", ylim=(-0.05, 1.1))
tittel = ax.set_title("")

def vis(j):
    linje.set_ydata(bilder[j])
    tittel.set_text(f"Tid {j*dt:.2f} s")

ani = FuncAnimation(fig, vis, frames=len(bilder), interval=100)
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```

Når rent vann kommer inn, er hele røret klart etter fem sekunder. Med fargestyrke 0,3 i innløpet kommer det farget vann etter den første flekken. Akkurat ved fem sekunder er den siste opprinnelige målingen fra $x=0$ ved utløpet.

**Kontroll.** Etter tolv steg er det gått tre sekunder. Toppen skal være ved 8 m, akkurat som med formelen i fane 5.1. Kopiering ett punkt per steg virker her fordi vi har tilpasset tidssteget til hastigheten og avstanden mellom punktene.

I fane 5.4 og i ukesoppgaven er `u` en NumPy-tabell og ikke en liste. Da regner `+` og `*` med hvert tall for seg. Vi bruker derfor en løkke over punktene.
