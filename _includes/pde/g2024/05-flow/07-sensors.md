### Vil måler nummer to varsle?

To målere står $d=3{,}5$ m fra hverandre langs et rør. Begge registrerer fargestyrke fra 0 til 1 hvert halve sekund med samme klokke. Måler 2 varsler ved verdier **over 0,80**. Kan vi forutsi varselet fra den første måleserien?

I et eget forsøk fulgte vi et merke i vannet. Det passerte 1 m ved 0,5 s og 5 m ved 2,5 s. Bruk disse tallene til å finne $c$ i m/s. Da kan vi bruke hele den andre serien til å prøve modellen.

| Tid (s) | Måler 1 | Måler 2 |
|---:|---:|---:|
| 0,0 | 0,00 | 0,00 |
| 0,5 | 0,00 | 0,00 |
| 1,0 | 0,10 | 0,00 |
| 1,5 | 0,50 | 0,00 |
| 2,0 | 1,00 | 0,00 |
| 2,5 | 0,45 | 0,04 |
| 3,0 | 0,10 | 0,28 |
| 3,5 | 0,00 | 0,69 |
| 4,0 | 0,00 | 0,74 |
| 4,5 | 0,00 | 0,33 |
| 5,0 | 0,00 | 0,09 |
| 5,5 | 0,00 | 0,01 |
| 6,0 | 0,00 | 0,00 |

### Mellom to avlesninger

Hvis fargen følger vannet uten å spre seg, er den konstant langs en [karakteristikk](#characteristics). Transporttiden er $d/c$. Ved måler 2 venter vi derfor

$$
s_2(t)=s_1(t-d/c).
$$

Legg transporttiden til tidspunktet for den første toppen. Treffer vi en avlesning? Ved 3,5 s må vi se tilbake til 1,75 s. Vi trekker en rett linje mellom målingene ved 1,5 og 2 s. Hvilken verdi får du midt imellom?

Kjør vinduene i rekkefølge. Vi tegner hele den forskjøvne kurven innenfor forsøket og markerer også forutsigelsene ved måletidene. Før $d/c$ måtte vi ha kjent innløpet før start. Vi utelater disse punktene.

```{.pyodide-python}
#| label: pde-flow-sensor-delay
#| task: "Bruk et uavhengig merke til å bestemme farten. Forskyv måler 1 med d/c og sammenlign med måler 2. Skill toppen på kurven fra de verdiene vi får ved avlesning hvert halve sekund."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

t = np.arange(13)*0.5
s1 = np.array([0, 0, .10, .50, 1, .45, .10, 0, 0, 0, 0, 0, 0])
s2 = np.array([0, 0, 0, 0, 0, .04, .28, .69, .74, .33, .09, .01, 0])
d = 3.5
c = (5-1)/(2.5-0.5)
forsinkelse = d/c
gyldig = t[t >= forsinkelse]
anslag = np.interp(gyldig-forsinkelse, t, s1)
print("Ventet topptid (s):", t[s1.argmax()] + forsinkelse)
print("Største anslag ved avlesning:", max(anslag))

fig, ax = plt.subplots(figsize=(3.2, 3.6), dpi=80, layout="constrained")
ax.plot(t, s1, "o:", label="Måler 1")
ax.plot(t, s2, "s-", label="Måler 2")
ax.plot(t+forsinkelse, s1, "k--", label="Forskjøvet")
ax.plot(gyldig, anslag, "kx", label="Ved avlesning")
ax.set(xlim=(0, 6), xlabel="Tid (s)", ylabel="Fargestyrke")
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

### La måler 1 styre innløpet

Vi antar klart vann mellom målerne ved start. Bruk $u(0,t)=s_1(t)$ og la vannet strømme fritt ut ved $x=d$. Vi regner med mindre tidssteg enn tiden mellom avlesningene. Ved hvert nytt tidspunkt henter vi innløpsverdien fra den samme rette linjen mellom målingene.

Med sju intervaller er $h=0{,}5$ m. Vi prøver $\Delta t=0{,}25$ s og $0{,}125$ s. Begge oppfyller [stabilitetskravet](#upwind) $0<\nu=c\Delta t/h\le 1$. Hvilken beregning vil gi høyest topp?

Vi måler bredden i sekunder mellom de to stedene kurven krysser halvparten av sin egen topphøyde. Les av omtrent hvor bred toppen i måler 2 er før du kjører. I koden er `a` og `b` første og siste plass på eller over halv høyde. På den fallende siden leser vi punktene baklengs slik at fargestyrken øker når vi interpolerer.

```{.pyodide-python}
#| label: pde-flow-measured-inlet
#| task: "Bruk samme målte innløp med to stabile couranttall. Sammenlign topptid, høyde og bredde ved halv høyde. Vurder grensen 0,80 på beregningsgitteret og ved de faktiske måletidene."
#| feedback-policy: measurement-study
def topp(tidspunkt, y):
    i = y.argmax()
    halv = y[i]/2
    # Les av tiden på stigende og fallende side av én topp
    over = np.flatnonzero(y >= halv)
    a, b = over[0], over[-1]
    venstre = np.interp(halv, y[[a-1, a]], tidspunkt[[a-1, a]])
    hoyre = np.interp(halv, y[[b+1, b]], tidspunkt[[b+1, b]])
    print("Tid (s), høyde, bredde (s):")
    print(tidspunkt[i], round(y[i], 3), round(hoyre-venstre, 3))

n = 7
h = d/n
print("Måler 2")
topp(t, s2)
fig, ax = plt.subplots(figsize=(3.2, 3.6), dpi=80, layout="constrained")
ax.plot(t, s2, "o:", label="Måler 2")
ax.axhline(0.80, color="grey", linestyle=":", label="Grense")
for nu, stil in [(1, "-"), (0.5, "--")]:
    dt = nu*h/c
    t_steg = np.arange(int(6/dt)+1)*dt
    inn = np.interp(t_steg, t, s1)
    u = np.zeros(n+1)
    u[0] = inn[0]
    ut = np.zeros(len(t_steg))
    for j in range(1, len(t_steg)):
        ny = u.copy()
        ny[0] = inn[j]
        ny[1:] = (1-nu)*u[1:] + nu*u[:-1]
        u = ny
        ut[j] = u[-1]
    print("Couranttall", nu)
    topp(t_steg, ut)
    avlest = np.interp(t[t <= t_steg[-1]], t_steg, ut)
    print("Maks ved avlesning:", round(max(avlest), 3))
    ax.plot(t_steg, ut, stil, label=f"ν = {nu}")
ax.set(xlabel="Tid (s)", ylabel="Fargestyrke")
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

Prøv `n = 14` og deretter `n = 28`. Da halveres også tidsstegene hver gang. Hvilke beregninger passerer grensen **mellom** avlesningene? Ville en måler som bare sjekker hvert halve sekund, ha varslet?

Ved $\nu=1$ flyttes hver innløpsverdi én rute per steg. Ved $\nu=0{,}5$ blander vi naboverdier. Forskjellen mellom beregningene skyldes numerisk diffusjon. En bred målt topp kan også skyldes fysisk spredning, treg respons i måleren eller at vi bommet på toppen mellom to avlesninger. Hvilket nytt forsøk kunne skilt to av disse forklaringene?
