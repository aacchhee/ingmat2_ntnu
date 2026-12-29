### Når kommer pulsen tilbake?

Den venstre enden av en 2,20 m lang streng beveger seg opp og ned. Høyre ende er festet. Kan vi forutsi når en topp kommer tilbake som en bølgedal?

Her er eksempeldata slik vi kan lese dem av i et videoopptak med 100 bilder per sekund. Bilde 0 svarer til $t=0$. Følg samme topp i tre bilder.

| Bilde | Sted (m) | Utslag (cm) |
|---:|---:|---:|
| 10 | 0,00 | 1,00 |
| 20 | 0,40 | 0,99 |
| 40 | 1,20 | 0,98 |

Fra bilde 20 til bilde 40 går det $20/100$ s. Da blir bølgefarten $c=(1{,}20-0{,}40)/0{,}20=4$ m/s. Hvor mye endres anslaget hvis du leser av den siste posisjonen ett bilde for sent?

Toppen forlater venstre ende ved $t_0=0{,}10$ s. På vei tilbake til punktet $x$ har den gått først $L$ meter og så $L-x$ meter. Derfor venter vi å se en dal ved

$$
t_{\rm retur}=t_0+\frac{2L-x}{c}.
$$

Regn ut bildenummeret for $x=0{,}40$ m. Hvorfor skifter utslaget [fortegn ved den faste enden](#reflection)?

### Gi enden et nytt utslag i hvert tidssteg

Vi beholder bølgeligningen og endrer venstre randbetingelse.

$$
\begin{aligned}
u_{tt}&=c^2u_{xx},\\
u(0,t)&=g(t),\qquad u(L,t)=0.
\end{aligned}
$$

Strengen er rett og i ro ved start. Vi velger en avrundet puls $g(t)=\sin^4(\pi t/0{,}2)$ cm de første 0,2 sekundene og null etterpå. Både utslaget og hastigheten er null ved start og slutt av pulsen.

I de indre punktene bruker vi [første steg fra 6.2](#time-stepping). Siden både starthastigheten og krumningen er null, er første indre rad også null. Venstre ende skal allerede da få $g(\Delta t)$. Vi fyller inn hele venstre kolonne på forhånd og regner bare på de indre kolonnene. Med $h=0{,}02$ m og $\Delta t=0{,}005$ s er $\nu=c\Delta t/h=1$, akkurat på stabilitetsgrensen.

Kjør vinduene i rekkefølge. Hvor langt fra hverandre i tid venter du å se toppen og dalen ved målepunktet?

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

Flytt `sted` til 1,20 m. Hvilken av de to pulsene i kurven kommer tidligere? Sammenlign høyden med videoavlesningen. Hvilke små avvik kan skyldes avlesningen eller demping som modellen mangler?

### Fra én puls til mange svingninger

Nå driver vi enden med frekvens $f=2{,}5$ Hz. Det betyr 2,5 svingninger per sekund. Vi lar amplituden øke gradvis fra null slik at strengen fortsatt starter i ro. Når amplituden har nådd 1 cm, er $g(t)=\sin(2\pi f t)$ cm.

En bølge går én bølgelengde $\lambda$ i løpet av perioden $T=1/f$. Da er $c=f\lambda$. I en [stående bølge](#standing-waves) er det en halv bølgelengde mellom naboknuter. Bruk farten fra bildene. Hvor langt fra den faste enden venter du å finne de to neste knutene?

Vi ser på det siste sekundet. Et punkt kan passere null mange ganger uten å være en knute. Finn derfor punktene der **det største absolutte utslaget** gjennom hele sekundet er nær null.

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

Les av to naboknuter, doble avstanden og regn ut $f\lambda$ i m/s. Prøv så `f = 3`. Hvor nøyaktig kan du lese av en knute med 2 cm mellom punktene?

Her ser vi et tilnærmet stående mønster. Bevegelsen fra oppstarten kan fortsatt være med fordi vi har utelatt demping. Høyre ende er alltid en knute. Den drevne enden beveger seg selv når mønsteret ser stabilt ut. Formelen $f_p=pc/(2L)$ i fane 6.4 gjelder egenfrekvensene med **to faste ender**. Vi kan derfor ikke kreve at et drevet forsøk har et helt antall halve bølgelengder langs strengen.
