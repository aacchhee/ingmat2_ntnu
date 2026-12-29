### Kan vi fjerne en spiss og beholde to topper?

En måling av tykkelsen langs en plate viser en smal spiss og to brede forhøyninger. En ny avlesning bekrefter de to brede toppene. Spissen er en målefeil. Hvor mye kan vi glatte før vi mister skillet mellom toppene?

Vi bruker **varmeligningen som filter**. Legg målingene langs en tenkt stav som startverdier. Der kurven krummer kraftig, endres verdiene raskt. Vi stopper mens vi fremdeles ser trekkene vi vil beholde.

$$
u_\tau=\kappa u_{xx},\qquad u(x,0)=s(x).
$$

Her er $x$ stedet vi målte, og $s(x)$ er målingen. Vi velger en **kunstig diffusjonstid** $\tau$ uten enhet. Den forteller hvor langt vi har kommet i glattingen. Platen endrer seg ikke mens vi regner. Underveis står hvert punkt på samme sted.

### A. Følg dalen mellom toppene

Vi måler avvik fra ønsket tykkelse i mikrometer (µm) for hver millimeter. Med $h=1$ mm, $\kappa=1$ mm² og $\Delta\tau=0{,}25$ blir nabovekten $r=0{,}25$. Ved spissen er naboene 0, så første steg gir $6+0{,}25(0-12+0)=3$ µm. Hvor mye synker toppen med naboene 5 og 6?

Vi bruker samme regnestykke som i `euler_steg(u, r)` i [Basic python](#basicpython). Hent alle tre tallene fra forrige rad. Hold endene fast fordi vi stoler på de to ytterste målingene. En feil der ville påvirket punktene innenfor også.

$$
\begin{aligned}
r&=\frac{\kappa\Delta\tau}{h^2},\\
M_{\rm ny}&=M+r(V-2M+H).
\end{aligned}
$$

Avstanden $h$ må være den samme mellom alle naboene. Bruk [stabilitetskravet](#stability) $0\le r\le 1/2$. Ved grensen kan annenhver verdi være for høy og annenhver for lav uten at mønsteret dempes i det indre.

**Før du kjører**, pek ut dalen i tallrekken. Tror du at spissen ved 2 mm fortsatt er en egen topp når dalen forsvinner? Kjør vinduene i denne fanen ovenfra og ned.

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

Prøv `m = 4` og `m = 5`. Les tallene ved 7, 8 og 9 mm når du er i tvil. En dal må ligge lavere enn begge naboene. Hva kunne du ha konkludert med om platen hvis du bare fikk se kurven etter 12 steg?

### Flere steg kan bety to forskjellige ting

Etter $m$ steg er $\tau=m\Delta\tau$. Med verdiene for platen er $r=\Delta\tau$.

- Behold steglengden og doble antall steg. Da dobler du diffusjonstiden og glatter mer.
- Halver steglengden og doble antall steg. Da kommer du til **samme** diffusjonstid. Du undersøker hvor nøyaktig Euler regner.

Vi velger $\tau=1$. Hvor mye tror du den største forskjellen mellom to beregninger avtar for hver halvering? Se på forskjellen i alle de 17 punktene.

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

Prøv `tau = 2`. Hvilken vekt får du med fire steg? Avtakende forskjeller ved fast $\tau$ tyder på [konvergens i tid](#error) på dette gitteret. De forteller oss lite om hvor mange forhøyninger det faktisk er på platen.

### B. Blir hastigheten riktigere?

I [forsøket med sleden](pde-02-grid.qmd#noisy-data) ble en liten posisjonsfeil forsterket ved derivasjon. Nå kjører vi to nye forsøk. Her er $x$ i filteret **måletiden** $t$ i sekunder. Avstanden mellom målingene er $h=0{,}1$ s. Velg $\kappa=0{,}01$ s². Da gir $\Delta\tau=0{,}25$ igjen $r=0{,}25$. Ett filtersteg flytter ingen av måletidene.

Vi lager prøvedata fra en kjent bevegelse med posisjon i cm og hastighet i cm/s.

$$
\begin{aligned}
s(t)&=20t+4\sin(\pi t),\\
v(t)&=20+4\pi\cos(\pi t).
\end{aligned}
$$

Til posisjonen legger vi to ulike rekker med målefeil i mm. Referansehastigheten kommer fra formelen, uavhengig av målefeilene og filteret. Vi bruker samme sentrale differanse før og etter glatting. På de 19 indre tidspunktene regner vi ut gjennomsnittet av de absolutte hastighetsfeilene.

**Velg varighet på en egen prøveserie.** Vil 32 steg gi minst feil? Se spesielt på hva som skjer med stigningen når kurven blir nesten rett.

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

Sammenlign ved 1 s. Hvilket anslag skjuler mest av den virkelige fartsreduksjonen? Hvis du nå velger på nytt ut fra kontrollserien, hvorfor trenger du enda en serie for å vurdere det nye valget?
