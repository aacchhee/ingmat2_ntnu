### Hvilke opplysninger trenger vi?

Legg en 4 cm lang stav med en varm midte mellom to kjøleblokker. Begge endene holdes på 20 °C. Vi måler $x$ i cm og $t$ i sekunder og setter $\kappa=0{,}25$ cm²/s. Vi skal finne en funksjon som oppfyller tre krav.

1. **Ligning** i det indre, $u_t=0{,}25u_{xx}$ for $0<x<4$ og $t>0$.
2. **Randbetingelser** ved endene, $u(0,t)=u(4,t)=20$.
3. **Startbetingelse** langs hele staven, $u(x,0)=20+40\sin(\pi x/4)$.

En randbetingelse kan også si at en ende er **isolert**. Da går det ingen varme gjennom enden, så $J=0$, og [Fouriers lov](#heat-flow) gir $u_x=0$ der.

Ved start er temperaturen i midten 60 °C. Hvorfor passer en sinuskurve så godt her? Den er null i begge ender og får samme form tilbake når vi deriverer to ganger, med en faktor foran. Vi prøver derfor å la bare høyden over 20 grader avta med tiden.

For en stav av lengde $L$ har denne sinuskurven **bølgetall** $k=\pi/L$. Her er $k=\pi/4$ cm⁻¹. Vi prøver $u(x,t)=20+A(t)\sin(kx)$. Da er

$$
\begin{aligned}
u_t &= A'(t)\sin(kx),\\
u_{xx} &= -k^2 A(t)\sin(kx).
\end{aligned}
$$

For at ligningen skal gjelde på hele staven, må $A'=-\kappa k^2 A$. Vi kjenner denne typen vekstligning. Med $A(0)=40$ blir løsningen

$$
A(t)=40e^{-\kappa k^2t}.
$$

### Hvor lenge er midten varm?

Se på temperaturforskjellen mellom midten og endene. Hva er temperaturen i midten når **denne forskjellen** er halvert?

I `for`-løkken får `t` verdiene 0, 4 og 8 etter tur. De innrykkede linjene kjøres én gang for hver verdi. Første gang er `t = 0`, så `A` blir 40 og vi tegner starttemperaturen. `f"{t} s"` setter inn tiden i teksten ved kurven.

```{.pyodide-python}
#| label: pde-readings-cooling-profiles
import numpy as np
import matplotlib.pyplot as plt

k = np.pi/4
kappa = 0.25
x = np.linspace(0, 4, 101)
fig, ax = plt.subplots()
for t in [0, 4, 8]:
    A = 40*np.exp(-kappa*k**2*t)
    u = 20 + A*np.sin(k*x)
    ax.plot(x, u, label=f"{t} s")
    print(t, "s, midten:", round(20+A, 2), "°C")
ax.set(xlabel="Sted (cm)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```

**Prøv i par.** Endre tiden i listen til dere kommer innenfor 0,1 °C av temperaturen dere søker. La én lese av figuren og én kontrollere utskriften. Bytt roller og sjekk tiden ved å løse $e^{-\kappa k^2t}=1/2$. Hvorfor blir det feil å halvere 60 °C?

Dette er en **analytisk løsning**. Vi har en formel som gjelder for alle steder og tider i forsøket. I [uke 4](pde-04-rod.qmd#rod-check) skal vi bruke den som kontroll når vi bare regner ut noen få verdier om gangen.

### Hvorfor kan den ene enden være kald?

Det tar tid å varme opp hele staven. Med faste randbetingelser får vi etter lang tid $u_{xx}=0$, så temperaturprofilen er rett. Hvis vi varmer den ene enden, kan den andre holde seg kald så lenge noe leder varmen bort der. Isolerer vi i stedet den andre enden, får hele staven etter hvert samme temperatur som den varme enden.
