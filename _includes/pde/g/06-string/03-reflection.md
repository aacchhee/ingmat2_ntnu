### Hvorfor snur fortegnet?

Ved en fast ende må summen av den innkommende og den reflekterte bølgen være null til enhver tid. Plasserer vi enden ved $x=0$, kan vi skrive en bølge som går mot venstre som $f(x+ct)$. Den reflekterte bølgen $-f(ct-x)$ går mot høyre. Ved $x=0$ får vi $f(ct)-f(ct)=0$. En topp kommer derfor tilbake som en bølgedal.

Summen av de to bølgene løser også bølgeligningen, fordi ligningen er **lineær**: $u$ og de deriverte er bare ganget med tall og lagt sammen. Da er summen av to løsninger igjen en løsning, og det samme er et tall ganger en løsning. Varmeligningen og transportligningen er også lineære. I Poissons ligning står kilden $q$ alene på høyre side. Dobler vi $q$, dobles derfor økningen over 20 °C, slik du kan se i [ukesoppgaven om platen](pde-03-plate.qmd#weekly-problem). I $u_t+uu_x=0$ er $c$ i transportligningen byttet ut med $u$. Den ligningen er ikke lineær, og summen av to løsninger er vanligvis ingen løsning.

### Følg toppene i animasjonen

For å se bevegelsen bedre bruker vi nå $h=0{,}25$ m og $\Delta t=0{,}25$ s. Bølgefarten er fremdeles 1 m/s. Startformen er en trekant med høyde 2 cm og bredde 2 m. Endene holdes fast på null gjennom hele forsøket.

Se på bevegelsen like før og like etter fem sekunder. Hvilket fortegn har utslaget når bølgene kommer tilbake? Kjør gjerne på nytt med `topp = 3` for å flytte starttoppen til venstre.

```{.pyodide-python}
#| label: pde-string-reflection-animation
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

topp = 5
dt = 0.25
x = [i/4 for i in range(41)]
start = [2*max(0, 1-abs(sted-topp)) for sted in x]
u = [0]*41
for i in range(1, 40):
    u[i] = (start[i-1] + start[i+1])/2

bilder = [start, u]
for steg in range(2, 81):  # Fra steg 2 til steg 80, altså 20 s i alt
    forrige = bilder[-2]
    ny = [0]*41
    for i in range(1, 40):
        ny[i] = u[i-1] + u[i+1] - forrige[i]
    u = ny
    bilder.append(u)

# Tegn kurvene på samme akser gjennom hele forsøket
fig, ax = plt.subplots(figsize=(6, 3))
linje, = ax.plot(x, bilder[0])
ax.set(xlabel="Sted (m)", ylabel="Utslag (cm)", ylim=(-2.3, 2.3))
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

`bilder[-2]` er det nest siste bildet i listen. Når `topp = 5`, har de to bølgene like langt til hver sin ende. En bølge som reflekteres ved en fast ende, kommer tilbake med motsatt fortegn. Etter ti sekunder møtes de i midten og gir et utslag på $-2$ cm.

::: {.reading-step title="Gå i dybden · Hva om vi slipper strengen nærmere den ene enden?"}
Vi fester begge endene av en 10 m lang streng. Denne gangen løfter vi strengen 3 m fra venstre ende og slipper den fra ro. Bølgefarten er 1 m/s. Hold blikket på stedet der vi slapp. Kommer de to delene tilbake dit samtidig?

Den ene toppen går 3 m til venstre og 3 m tilbake. Etter **6 s** passerer den startstedet som en dal. Den andre må gå 7 m til høyre og 7 m tilbake. Den kommer som en dal etter **14 s**.

Begge har snudd fortegn én gang. Forskjellen på åtte sekunder kommer av veien de har gått. Prøv å flytte startpunktet én meter mot midten. Da blir turene 8 og 12 m, og du trenger bare å vente fire sekunder mellom dalene.
:::

### Tre forsøk med en topp

| Modell | Hva ser vi? | Hva trenger vi ved start? |
|:---|:---|:---|
| [Varmeledning](pde-04-rod.qmd#hot-spot) | Toppen blir lavere og bredere. | Temperaturen langs staven. |
| [Transport](pde-05-flow.qmd#inflow-outflow) | Toppen flytter seg og beholder formen. | Fargen langs røret. |
| Bølger | Toppen deler seg når vi slipper strengen fra ro. | Både utslag og hastighet på tvers. |

I tillegg må vi vite hva som skjer ved grensene. I staven gir vi temperaturen i endene som **randverdier**, eller vi lar en ende være **isolert**. Strengen er festet i begge ender. I røret gir vi bare fargen på vannet som kommer inn. For platen i [likevekt](pde-03-plate.qmd#laplace) trengte vi ingen starttid i det hele tatt.
