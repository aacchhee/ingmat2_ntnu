### Vil måler nummer to varsle?

To målere med samme klokke registrerer fargestyrken i et rør hvert halve sekund. Avstanden er $d=3{,}5$ m. Kan vi bruke måler 1 til å forutsi om måler 2 vil registrere en verdi **over 0,80**?

I et eget forsøk passerte et merke 1 m ved 0,5 s og 5 m ved 2,5 s. Finn farten $c$ i m/s før du ser på måler 2.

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

Når kommer toppen? Ved 3,5 s må vi se tilbake til 1,75 s. Anslå verdien midt mellom målingene ved 1,5 og 2 s.

Kjør vinduene i rekkefølge. Kryssene viser hva vi venter ved avlesningene. Vi utelater tider før $d/c$ siden vi mangler data fra før start.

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

Røret har klart vann ved start og fritt utløp. Ved hvert steg finner vi innløpsverdien $u(0,t)=s_1(t)$ ved lineær interpolasjon mellom de samme målingene.

Med sju intervaller er $h=0{,}5$ m. Tidsstegene 0,25 s og 0,125 s oppfyller begge [stabilitetskravet](#upwind) $0<\nu=c\Delta t/h\le 1$. Hvilket gir høyest topp?

Les også av **bredden** i sekunder mellom de to tidene da kurven passerer halvparten av sin egen topphøyde. For måler 2 ser du etter verdien 0,37.

```{.pyodide-python}
#| label: pde-flow-measured-inlet
#| task: "Bruk samme målte innløp med to stabile couranttall. Sammenlign topptid, høyde og bredde ved halv høyde. Vurder grensen 0,80 på beregningsgitteret og ved de faktiske måletidene."
#| feedback-policy: measurement-study
n = 7
h = d/n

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
    print("Topptid (s):", t_steg[ut.argmax()])
    print("Høyde:", round(max(ut), 3))
    avlest = np.interp(t[t <= t_steg[-1]], t_steg, ut)
    print("Maks ved avlesning:", round(max(avlest), 3))
    ax.plot(t_steg, ut, stil, label=f"ν = {nu}")
ax.set(xlabel="Tid (s)", ylabel="Fargestyrke")
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

Sammenlign topptid, høyde og bredde med måler 2. Ville en alarm som overvåker kurven kontinuerlig, ha varslet i begge beregningene? Hva med en alarm som bare sjekker hvert halve sekund?

Prøv `n = 28`. Begge tidsstegene blir da en firedel så lange. Endringen ved $\nu=0{,}5$ skyldes numerisk diffusjon. En bred målt topp kan også skyldes fysisk spredning eller treg respons i måleren. Hvordan kunne du skilt disse forklaringene?
