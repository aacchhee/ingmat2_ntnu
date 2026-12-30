### Hva hvis vannet bare rekker en halv rute?

Røret har målepunkter med avstand $h$. Vannet beveger seg mot høyre med hastighet $c>0$. I løpet av $\Delta t$ sekunder forflytter det seg $c\Delta t$ meter. Vi må altså se $c\Delta t$ meter **til venstre** for å finne fargen som snart kommer til punkt $i$.

Vi kaller $\nu=c\Delta t/h$ for **couranttallet**. Som i [kapittel 4](pde-04-rod.qmd#euler) teller $i$ punkter og $j$ tidssteg i $u_i^j$. Hvis $0\leq\nu\leq1$, ligger stedet mellom punkt $i-1$ og punkt $i$. Trekker vi en rett linje mellom de to gamle verdiene, får vi

$$
u_i^{j+1}=(1-\nu)u_i^j+\nu u_{i-1}^j.
$$

For eksempel vil $\nu=0{,}5$ gi gjennomsnittet av verdiene. Ved $\nu=1$ kopierer vi naboen, akkurat som i animasjonen. Dette kalles **oppstrømsmetoden** fordi vi bruker naboen vannet kommer fra.

Vi får den samme formelen fra transportligningen. Bruk en foroverdifferanse i tid og en bakoverdifferanse i rom,

$$
\frac{u_i^{j+1}-u_i^j}{\Delta t}
=-c\frac{u_i^j-u_{i-1}^j}{h}.
$$

Løs for $u_i^{j+1}$ og sammenlign. Når $c<0$, må vi i stedet bruke naboen til høyre og la $\nu=|c|\Delta t/h$.

Gjentatte gjennomsnitt kan gjøre toppen lavere og bredere selv uten blanding i røret. Det kalles **numerisk diffusjon**.

::: {.reading-step title="Gå i dybden · Hvilken nabo følger strømmen?"}
En topp passerer første måler ved 2 s. Den neste står 6 m lenger mot høyre. Med $c=1{,}5$ m/s går det $6/1{,}5=4$ s. Vi venter toppen ved $2+4=6$ s.

Ta nå ett steg med $h=1$ m og $\Delta t=0{,}2$ s. Naboens vekt er $1{,}5\cdot0{,}2/1=0{,}3$. Fargestyrkene fra venstre er 0,9, 0,5 og 0,1.

- Mot høyre kommer vannet fra venstre. Vi får $0{,}7\cdot0{,}5+0{,}3\cdot0{,}9=0{,}62$.
- Snu strømmen til $-1{,}5$ m/s. Vi får $0{,}35+0{,}3\cdot0{,}1=0{,}38$. Nå går toppen bort fra måleren til høyre.
:::

### Hvor stort tidssteg kan vi ta?

For $\nu>1$ kommer vannet fra et sted lenger borte enn nærmeste nabo. Vekten $1-\nu$ blir negativ. Prøv å regne ut neste verdi for $u_i^j=1$, $u_{i-1}^j=0$ og $\nu=1{,}2$. Svaret ligger utenfor den fysiske skalaen fra 0 til 1. Stabilitetskravet for denne metoden er

$$
\frac{|c|\Delta t}{h}\leq 1.
$$

Dette **CFL-kravet** sikrer at vannet rekker høyst én rute per steg. Kan to stabile beregninger likevel gi ulike råd om varsling?

### To målere og en transporttid {#two-sensors}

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

#### Mellom to avlesninger

Hvis fargen følger vannet uten å spre seg, er den konstant langs en [karakteristikk](#characteristics). Transporttiden er $d/c$. Ved måler 2 venter vi derfor

$$
s_2(t)=s_1(t-d/c).
$$

Merket brukte 2 s på 4 m. Med denne farten, 2 m/s, bruker fargen 1,75 s mellom målerne. Legg denne tiden til tidspunktet for toppen ved måler 1. Leser måler 2 av akkurat da?

Ved 3,5 s må vi se tilbake til 1,75 s. Anslå verdien midt mellom målingene ved 1,5 og 2 s.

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

Den stiplede kurven har en topp ved 3,75 s. Måleren leser av ved 3,5 og 4 s. Da ligger begge kryssene under 0,80. Flytt begge avlesningene et kvart sekund fram i tid på tegningen. Nå treffer den første avlesningen toppen ved 3,75 s. Vi har holdt kurven fast og bare flyttet avlesningene.

::: {.reading-step title="Gå i dybden · Hva om vi begynner å måle et halvt sekund senere?"}
En måler i et rør sjekker fargestyrken én gang i sekundet. Alarmen går hvis verdien er over 0,80. Vi kjenner hele forløpet fra en prøvekjøring. Ved 2 s er styrken 0,60. Den stiger jevnt til 1,00 ved 2,5 s og faller jevnt til 0,60 ved 3 s. Resten av tiden ligger den under alarmgrensen.

Først leser vi av ved hele sekunder. Da ser vi 0,60 både ved 2 s og ved 3 s. Alarmen er stille.

Så starter vi målingene et halvt sekund senere og gjentar den samme prøvekjøringen. Nå treffer vi toppen ved 2,5 s og alarmen går. Vi måler like ofte begge gangene. **Det er tidspunktet for den første avlesningen som avgjør om vi ser toppen.** Ville det hjulpet å lese av fire ganger i sekundet med jevne mellomrom? Ja, styrken er over 0,80 fra like etter 2,25 s til like før 2,75 s. Da får vi minst én avlesning over grensen så lenge måleren er i gang under hele forsøket.
:::

#### La måler 1 styre innløpet

Nå lar vi måleren lese av ved de opprinnelige tidene. Vi skal undersøke om selve regnemetoden kan gjøre toppen lavere. Røret har klart vann ved start og fritt utløp. Ved hvert steg finner vi innløpsverdien $u(0,t)=s_1(t)$ ved lineær interpolasjon mellom de samme målingene.

Med sju intervaller er $h=0{,}5$ m. Tidsstegene 0,25 s og 0,125 s oppfyller begge stabilitetskravet $0<\nu=c\Delta t/h\le 1$. Hvilket gir høyest topp?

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

Sammenlign først «Høyde» for de to beregningene. Dette er de største verdiene på hvert beregningsgitter. Sammenlign så «Maks ved avlesning». Her ser du den høyeste verdien alarmen får med seg når den sjekker hvert halve sekund. I hvilke tilfeller ville den varslet?

Sammenlign topptid, høyde og bredde med måler 2. Kan du se forskjell på en topp som er blitt lavere i beregningen og en topp vi har gått glipp av mellom to avlesninger?

Velg et finere gitter, for eksempel `n = 28`. Behold de samme målingene og sammenlign ved samme couranttall. Hvilken del av endringen kan du forklare med numerisk diffusjon? En bred målt topp kan også skyldes fysisk spredning eller treg respons i måleren. Hvordan kunne du skilt disse forklaringene?

Gi en anbefaling om tidsrommet mellom avlesningene. Bruk topptid og topphøyde til å forklare hva som kan gå tapt mellom to avlesninger. Hva trenger du flere målinger for å avgjøre?

::: {.reading-step title="Gå i dybden · En fargeflekk med kjent løsning"}

#### To beregninger av samme utslipp

Vi tar et 10 m langt rør, klart vann i innløpet og $c=2$ m/s. Begge beregningene skal stoppe etter 3 s. Prøv først 24 steg og så 12. Den nøyaktige toppen skal være på samme sted i begge forsøkene.

```{.pyodide-python}
#| label: pde-flow-upwind-comparison
import numpy as np
import matplotlib.pyplot as plt

n = 20
m = 24
T = 3
c = 2
x = np.linspace(0, 10, n+1)
h = 10/n
dt = T/m
nu = c*dt/h
print("Couranttall:", nu)

def f(x):
    return np.maximum(0, 1-abs(x-2))

u = f(x)
for steg in range(m):
    ny = u.copy()
    ny[0] = 0
    for i in range(1, n+1):
        ny[i] = (1-nu)*u[i] + nu*u[i-1]
    u = ny

eksakt = f(x-c*T)
print("Høyeste verdi:", max(u))
print("Største feil:", max(abs(u-eksakt)))
fig, ax = plt.subplots()
ax.plot(x, eksakt, "--", label="Nøyaktig")
ax.plot(x, u, "o-", label="Oppstrømsmetoden")
ax.set(xlabel="Sted (m)", ylabel="Fargestyrke")
ax.legend()
plt.show()
```

Hvilket valg flytter fargen nøyaktig én rute per steg?

:::
