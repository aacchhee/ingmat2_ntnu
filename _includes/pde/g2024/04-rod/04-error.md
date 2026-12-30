### Kan vi fjerne en spiss og beholde to topper? {#signal-filter}

To brede forhøyninger på en plate går igjen i flere målinger. En smal spiss viser seg å være en målefeil. Hvor mye kan vi glatte før de to forhøyningene ser ut som én?

Bruk målingene $s(x)$ som startverdier i varmeligningen. Der kurven krummer mest, endres verdiene raskest.

$$
u_\tau=\kappa u_{xx},\qquad u(x,0)=s(x).
$$

Her er $x$ målestedet. Den **kunstige diffusjonstiden** $\tau$ er uten enhet og styrer hvor mye vi glatter. Hvert punkt blir på samme sted.

#### A. Følg dalen mellom toppene

Vi måler avvik fra ønsket tykkelse i mikrometer (µm) for hver millimeter. Med $h=1$ mm, $\kappa=1$ mm² og $\Delta\tau=0{,}25$ blir nabovekten $r=0{,}25$. Ved spissen er naboene 0, så første steg gir $6+0{,}25(0-12+0)=3$ µm. Hvor mye synker toppen med naboene 5 og 6?

Vi bruker samme regnestykke som i `euler_steg(u, r)` i [Basic python](#basicpython). Hent alle tre tallene fra forrige rad. Hold endene fast fordi vi stoler på de to ytterste målingene. En feil der ville påvirket punktene innenfor også.

$$
\begin{aligned}
r&=\frac{\kappa\Delta\tau}{h^2},\\
M_{\rm ny}&=M+r(V-2M+H).
\end{aligned}
$$

Vi trenger jevn avstand $h$ og [stabile steg](#stability) med $0\le r\le 1/2$. Etter $m$ steg er $\tau=m\Delta\tau$.

- Dobler du antall steg med samme steglengde, glatter du mer.
- Halverer du samtidig steglengden, får du **samme diffusjonstid**.

::: {.reading-step title="Gå i dybden · Tre utsnitt av fem målinger"}
La `u` inneholde 0, 2, 6, 4 og 0 µm. Les én kolonne om gangen.

| Utsnitt | Første | Andre | Tredje |
|:--|--:|--:|--:|
| `V = u[:-2]` | 0 | 2 | 6 |
| `M = u[1:-1]` | 2 | 6 | 4 |
| `H = u[2:]` | 6 | 4 | 0 |

Med $r=0{,}25$ gir første kolonne $2+0{,}25(0-4+6)=2{,}5$ µm. I andre får vi $6+0{,}25(2-12+4)=4{,}5$ µm. Bruk fortsatt den gamle naboen 2. Tredje gir $4+0{,}25(6-8+0)=3{,}5$ µm. Endene står fast.
:::

Hva forsvinner først, spissen ved 2 mm eller dalen ved 8 mm? Kjør A før B. Den siste kontrollen er valgfri.

```{.pyodide-python}
#| label: pde-rod-filter-peaks
#| task: "Følg tykkelsesavvik i µm med ett punkt per mm. Finn når en smal spiss forsvinner som egen topp, og når de to brede toppene blir til én. Bruk naboverdiene ved dalen."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

def glatt(signal, r, m):
    if not 0 <= r <= 0.5:
        raise ValueError("Velg et stabilt steg")
    u = np.array(signal, dtype=float)
    for steg in range(m):
        ny = u.copy()
        V, M, H = u[:-2], u[1:-1], u[2:]
        ny[1:-1] = M + r*(V-2*M+H)
        u = ny
    return u

sted_mm = np.arange(17)  # Sted langs platen
tykkelse = [0, 0, 6, 0, 2, 5, 8, 6, 4, 6, 8, 5, 2, 0, 0, 0, 0]
m = 3
fig, ax = plt.subplots(figsize=(3.2, 3.6), dpi=80, layout="constrained")
for n, stil in [(0, "o:"), (m, "s-"), (12, "--")]:
    u = glatt(tykkelse, 0.25, n)
    print(n, "steg, 7–9 mm")
    print(u[7:10].round(3))
    ax.plot(sted_mm, u, stil, label=f"{n} steg")
ax.set(xlabel="Sted (mm)", ylabel="Avvik (µm)",
       xticks=range(0, 17, 2), ylim=(-0.5, 9))
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

Prøv `m = 4` og `m = 5`. Er verdien ved 8 mm fortsatt lavere enn begge naboene?

#### B. Blir hastigheten riktigere?

På platen fulgte vi ett sted, 8 mm fra kanten, mens vi glattet. Nå skal vi følge én avlesning, posisjonen til en slede etter 1 s. Hva skjer med farten vi beregner der når vi glatter posisjonene?

Vi vil dempe støy før vi [deriverer posisjonen](pde-02-grid.qmd#noisy-data). Nå er $x$ i filteret **måletiden** $t$ i sekunder. Med $h=0{,}1$ s, $\kappa=0{,}01$ s² og $\Delta\tau=0{,}25$ er $r=0{,}25$. Etter fire steg er $\tau=1$. Det betyr at vi har glattet den samme måleserien fire ganger. Avlesningen ved $t=1$ s gjelder fortsatt det samme øyeblikket.

Vi kjenner posisjonen i cm og referansehastigheten i cm/s.

$$
\begin{aligned}
s(t)&=20t+4\sin(\pi t),\\
v(t)&=20+4\pi\cos(\pi t).
\end{aligned}
$$

Vi legger ulike målefeil i mm til posisjonen i to forsøk. Før og etter glatting bruker vi samme sentrale differanse. Vi sammenligner med $v(t)$ fra formelen og tar gjennomsnittet av de absolutte feilene i de 19 indre punktene.

Akkurat som i utsnittene over har bare de indre punktene to naboer. Med 21 posisjoner gir `(u[2:]-u[:-2])/(2*h)` derfor 19 hastigheter. Sammenlign med modellen ved de samme tidene, `t[1:-1]`. Se [Matematikkverksted · Modell og målinger](guide-00-python.qmd#measurement-model).

**Velg antall steg på prøveserien.** Tror du 32 steg gir minst feil?

```{.pyodide-python}
#| label: pde-rod-filter-duration
#| task: "Velg antall filtersteg på en prøveserie med kjent hastighet. Sammenlign middelverdien av absolutt hastighetsfeil i cm/s for samme 19 tider. Forklar hvorfor lang glatting kan øke feilen."
#| feedback-policy: measurement-study
h = 0.1
t = np.linspace(0, 2, 21)
s = 20*t + 4*np.sin(np.pi*t)
referanse = 20 + 4*np.pi*np.cos(np.pi*t[1:-1])
feil_mm = [0, 3, -5, -2, 6, 2, -6, 5, -3, 1, 4,
           -5, 3, 6, -2, -4, 5, 2, -5, 3, 0]
prove = s + np.array(feil_mm)/10

def anslag(posisjon, m):
    u = glatt(posisjon, 0.25, m)
    return (u[2:]-u[:-2])/(2*h)

def middelfeil(v):
    return np.mean(abs(v-referanse))

for m in [0, 1, 2, 3, 4, 8, 16, 32]:
    print(m, "steg:", round(middelfeil(anslag(prove, m)), 3), "cm/s")
```

Skriv ned valget ditt og regn om til $\tau$. Sett `valgt` til antallet du valgte før du ser på neste serie. Tror du feilen blir like stor denne gangen?

```{.pyodide-python}
#| label: pde-rod-filter-validation
#| task: "Vurder et på forhånd valgt antall steg på en ny måleserie. Sammenlign hastigheten fra rå og glattede posisjoner med den uavhengige referansen. Hvor går ekte variasjon tapt?"
#| feedback-policy: measurement-study
valgt = 1  # Sett inn valget fra prøveserien
nye_feil_mm = [0, -6, 4, 2, -3, 5, 1, -4, 2, 5, -5,
               2, -6, 4, 2, -4, 5, -3, 2, -5, 0]
kontroll = s + np.array(nye_feil_mm)/10

fig, ax = plt.subplots(figsize=(3.2, 3.6), dpi=80, layout="constrained")
ax.plot(t[1:-1], referanse, "k-", label="Referanse")
for m, stil in [(0, "o:"), (valgt, "s--"), (32, "-.")]:
    v = anslag(kontroll, m)
    print(m, "steg:", round(middelfeil(v), 3), "cm/s")
    ax.plot(t[1:-1], v, stil, label=f"{m} steg")
ax.set(xlabel="Måletid (s)", ylabel="Hastighet (cm/s)")
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

Oppgi antall steg og feil før og etter glatting på kontrollserien. Sammenlign ved 1 s. Hvilket anslag skjuler mest av den virkelige fartsreduksjonen? Hvis du nå velger på nytt ut fra kontrollserien, hvorfor trenger du enda en serie for å vurdere det nye valget?

::: {.reading-step title="Gå i dybden · Kortere steg ved samme diffusjonstid"}

#### Valgfri kontroll med kortere steg

Gå tilbake til platen i A. Der er $r=\Delta\tau$. Vi holder $\tau=1$ fast og dobler antall steg hver gang. Hvor raskt avtar den største forskjellen mellom to beregninger på de samme 17 punktene?

```{.pyodide-python}
#| label: pde-rod-filter-convergence
#| task: "Halver Euler-steget ved fast diffusjonstid og samme 17 målinger. Bruk største forskjell i µm mellom to beregninger til å undersøke konvergens. Skill dette fra å øke diffusjonstiden."
#| feedback-policy: measurement-study
tau = 1
for m in [4, 8, 16, 32, 64]:
    r = tau/m
    u = glatt(tykkelse, r, m)
    if m > 4:
        print(m, "steg, største forskjell:", round(max(abs(u-forrige)), 4), "µm")
    forrige = u
```

Prøv `tau = 2`. Hvilken vekt får du med fire steg? Avtakende forskjeller ved fast $\tau$ tyder på konvergens i tid på dette gitteret. De forteller oss lite om hvor mange forhøyninger det faktisk er på platen.

:::

### Hvor nøyaktig er Euler på staven? {#rod-check}

Nå går vi tilbake til en stav som faktisk kjøles ned. Vi sammenligner temperaturer ved samme tidspunkt i sekunder. Denne gangen skal vi endre størrelsen på regnestegene og se om vi kommer nærmere en kjent løsning.

På staven fra kapittel 1 kan vi kontrollere feilen mot en kjent løsning. For glatte løsninger og stabile steg er feilbidragene vanligvis av størrelsesorden $\Delta t$ og $h^2$. Flere tidssteg alene fjerner ikke feilen i rom.

::: {.reading-step title="Gå i dybden · Kontroller mot den nøyaktige temperaturen"}

#### En løsning vi kjenner

Vi går tilbake til [staven fra kapittel 1](pde-01-readings.qmd#initial-boundary). Lengden er 4 cm, begge endene holdes på 20 °C og $\kappa=0{,}25$ cm²/s. Med $k=\pi/4$ og $b=\kappa k^2$ er den nøyaktige løsningen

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

Prøv $(n,m)=(8,16)$ og $(16,64)$. Hvorfor er $r$ uendret? Hvilket forhold venter du mellom de største absolutte feilene?

:::
