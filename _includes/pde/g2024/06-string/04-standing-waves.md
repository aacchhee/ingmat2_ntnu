### Hvor er knutene?

To like sterke sinusformede bølger med samme frekvens i hver sin retning kan danne en **stående bølge**. Med to faste ender i avstand $L$ kan vi bruke

$$
u(x,t)=A\sin(kx)\cos(\omega t).
$$

Bølgeligningen gir $\omega=ck$. Begge ender må ha null utslag, så $k=p\pi/L$ der $p=1,2,\ldots$ teller halve bølgelengder langs strengen. Perioden er $T=2\pi/\omega$. Punkter som står stille hele tiden, kalles **knutepunkter**. De ligger der $\sin(kx)=0$. Hvor ligger de for $p=2$?

::: {.reading-step title="Gå i dybden · Se mønsteret med to faste ender"}

#### Samme streng, flere svingemønstre

Vi velger $L=10$ m, $c=1$ m/s, $A=2$ cm og $p=2$. Finn knutepunktene før du tegner. Hvilket punkt kan du følge for å måle perioden?

```{.pyodide-python}
#| label: pde-string-standing-patterns
import numpy as np
import matplotlib.pyplot as plt

L = 10
c = 1
p = 2
k = p*np.pi/L
T = 2*L/(p*c)
x = np.linspace(0, L, 201)
fig, ax = plt.subplots()
for t in [0, T/4, T/2]:
    u = 2*np.sin(k*x)*np.cos(c*k*t)
    ax.plot(x, u, label=f"{t:.2f} s")
ax.set(xlabel="Sted (m)", ylabel="Utslag (cm)")
ax.legend()
plt.show()
print("Periode i sekunder:", T)
```

Ved $t=T/4$ er strengen rett. Hvilke punkter er likevel i bevegelse? Prøv `p = 3`.

:::

### En streng med drevet ende {#driven-end}

Så langt har begge endene stått fast. Nå bytter vi til en streng på 2,20 m og bruker hånden til å bevege venstre ende. Høyre ende er fortsatt festet. Kan vi finne bølgefarten på to måter, først med én puls og så med et mønster av knuter?

Vi sender én puls fra venstre. Når kommer toppen tilbake som en bølgedal?

**Legg en plan før du kjører.** Hvilke avstander og tider trenger du for å anslå farten fra en puls? Hvordan kan du kontrollere anslaget med knutepunktene?

Følg toppen i disse konstruerte videodataene. Ved 100 bilder per sekund svarer bilde 0 til $t=0$.

| Bilde | Sted (m) | Utslag (cm) |
|---:|---:|---:|
| 10 | 0,00 | 1,00 |
| 20 | 0,40 | 0,99 |
| 40 | 1,20 | 0,98 |

Finn $c$ fra bilde 20 og 40. Hva blir anslaget hvis toppen ved 1,20 m registreres i bilde 41 i stedet for 40?

Toppen forlater venstre ende ved $t_0=0{,}10$ s. På vei tilbake til $x$ har den gått $L$ meter ut og $L-x$ meter tilbake.

$$
t_{\rm retur}=t_0+\frac{2L-x}{c}.
$$

I hvilket bilde venter du en dal ved $x=0{,}40$ m? Forklar [fortegnet](#reflection).

#### Gi enden et nytt utslag i hvert tidssteg

Vi beholder bølgeligningen og endrer venstre randbetingelse.

$$
\begin{aligned}
u_{tt}&=c^2u_{xx},\\
u(0,t)&=g(t),\qquad u(L,t)=0.
\end{aligned}
$$

Strengen starter rett og i ro. Pulsen er $g(t)=\sin^4(\pi t/0{,}2)$ cm de første 0,2 sekundene og null etterpå. Både utslag og hastighet er null ved starten og slutten av pulsen.

I [første steg](#time-stepping) er starthastigheten og krumningen null. De indre punktene blir derfor stående, mens venstre ende får $g(\Delta t)$. Vi fyller hele venstre kolonne med randverdiene og oppdaterer bare de indre punktene.

Med $h=0{,}02$ m og $\Delta t=0{,}005$ s får vi $\nu=c\Delta t/h=1$. Kjør vinduene i rekkefølge.

I `U[j, i]` er rad `j` et tidspunkt og kolonne `i` et sted. `U[j, :]` viser hele strengen på ett bilde. `U[:, i]` følger ett sted gjennom alle bildene.

```{.pyodide-python}
#| label: pde-string-driven-pulse
#| task: "Følg en puls på en 2,20 m lang streng med én drevet og én fast ende. Bruk bilde 20 og 40 ved 100 bilder/s til å anslå bølgefarten. Forutsi og kontroller returtid og fortegn ved et valgt punkt."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

L, c = 2.2, 4
h, dt = 0.02, 0.005
nu = c*dt/h
x = np.linspace(0, L, round(L/h)+1)

def drevet(g):
    if not 0 < nu <= 1:
        raise ValueError("Sjekk tidssteget")
    U = np.zeros((len(g), len(x)))
    U[:, 0] = g  # Også ved start og i første steg
    # U[1, 1:-1] er null fordi strengen starter rett og i ro
    for j in range(1, len(g)-1):
        u = U[j]
        D = u[:-2] - 2*u[1:-1] + u[2:]
        U[j+1, 1:-1] = 2*u[1:-1] - U[j-1, 1:-1] + nu**2*D
    return U

t = np.arange(241)*dt
g = np.where(t < 0.2, np.sin(np.pi*t/0.2)**4, 0)
U = drevet(g)
sted = 0.40
i = round(sted/h)
kurve = U[:, i]
print("Topp og dal (s):", t[kurve.argmax()], t[kurve.argmin()])
fig, ax = plt.subplots(figsize=(3.2, 3.6), dpi=80, layout="constrained")
ax.plot(t, g, "--", label="Venstre ende")
ax.plot(t, kurve, label=f"Ved {sted} m")
ax.set(xlabel="Tid (s)", ylabel="Utslag (cm)",
       xticks=np.arange(0, 1.21, 0.2))
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

Flytt `sted` til 1,20 m. Kommer dalen tidligere eller senere? Hva kan forklare avviket mellom beregnet og avlest topphøyde?

#### Fra én puls til mange svingninger

Nå lar vi hånden gå opp og ned mange ganger. Vi driver enden med frekvens $f=2{,}5$ Hz og periode $T=1/f$. Amplituden øker gradvis fra null så strengen starter i ro. Etter 8,8 s er $g(t)=\sin(2\pi f t)$ cm.

Bølgen går én bølgelengde $\lambda$ per periode, så $c=f\lambda$. I en stående bølge er avstanden mellom naboknuter $\lambda/2$. Hvor langt fra den faste enden venter du de to neste knutene?

Med `axis=0` sammenligner vi tidspunktene i hver kolonne. Da får vi ett tall per sted.

Utskriftens lokale minima er mulige knuter. Sjekk i figuren at største absolutte utslag gjennom hele siste sekund er nær null der.

```{.pyodide-python}
#| label: pde-string-driven-nodes
#| task: "Anslå to naboknuter fra største absolutte utslag gjennom ett sekund. Finn bølgelengden og sammenlign f ganger bølgelengden med farten fra videobildene. Undersøk hva som skjer ved 3 Hz."
#| feedback-policy: measurement-study
f = 2.5
t = np.arange(2001)*dt
amplitude = np.sin(np.pi/2*np.minimum(t/8.8, 1))**2
g = amplitude*np.sin(2*np.pi*f*t)
U = drevet(g)
siste = U[t >= 9]
utslag = np.max(abs(siste), axis=0)
print("Periode (s):", 1/f)
for i in range(1, len(x)-1):
    if utslag[i-1] > utslag[i] < utslag[i+1]:
        print("Lite utslag ved", round(x[i], 2), "m")

fig, ax = plt.subplots(figsize=(3.2, 3.6), dpi=80, layout="constrained")
for rad in siste[::10]:
    ax.plot(x, rad, color="steelblue", alpha=0.45)
ax.plot(x, utslag, "k--", label="Største |utslag|")
ax.set(xlabel="Sted (m)", ylabel="Utslag (cm)", xlim=(0, L))
ax.legend(fontsize=9, ncol=2, loc="lower center",
          bbox_to_anchor=(0.5, 1))
plt.show()
```

Doble avstanden mellom to naboknuter og sammenlign $f\lambda$ med farten fra bildene. Prøv `f = 3`. Hvor presist kan du plassere knutene med 2 cm mellom punktene?

Uten demping kan oppstarten fortsatt påvirke mønsteret. Bare høyre ende er en fast knute. Formelen $f_p=pc/(2L)$ forutsetter to faste ender. Her beveger venstre ende seg, så strengen trenger ikke romme et helt antall halve bølgelengder.

**Konklusjon.** Oppgi begge fartsanslagene i m/s. Bruk usikkerheten på ett bilde og avstanden mellom gitterpunktene til å vurdere hvor godt anslagene stemmer overens.

::: {.reading-step title="Gå i dybden · Stemmer to anslag for farten?"}
I et annet forsøk går pulsen 0,90 m på 0,30 s. Det gir $0{,}90/0{,}30=3{,}0$ m/s.

Med 0,25 m mellom naboknutene er bølgelengden $2\cdot0{,}25=0{,}50$ m. Ved 6 Hz får vi $0{,}50\cdot6=3{,}0$ m/s.

Leser vi av 0,26 m i stedet, blir anslaget $2\cdot0{,}26\cdot6=3{,}12$ m/s. Én centimeter endrer svaret med $0{,}12/3=4$ prosent. Hvor presist kan du plassere en knute på bildet?
:::

Har opptakene ulike starttider eller enheter? Se [Matematikkverksted · Sammenlign to måleserier](guide-00-python.qmd#measurement-series).

Noen ganger ser vi pulsen tydelig på filmen, men det er vanskelig å plassere knutene. I andre opptak er det omvendt. Hvilke forsøk kan vi bruke til begge målingene? I [diskret matematikk](discrete-01-sets.qmd#wave-trials) sorterer vi forsøkene etter hva vi kan lese av.
