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

En halvering betyr at forskjellen går fra 40 til 20 grader. Løs $e^{-\kappa k^2t}=1/2$ ved å ta logaritmen på begge sider. Du får $t=\ln(2)/(\kappa k^2)$, omtrent 4,5 sekunder. Sammenlign med utskriften og prøv tidspunktet i koden.

Dette er en **analytisk løsning**. Vi har en formel som gjelder for alle steder og tider i forsøket. I [uke 4](pde-04-rod.qmd#error) skal vi bruke den som kontroll når vi bare regner ut noen få verdier om gangen.

### Hvorfor kan den ene enden være kald?

Varmen bruker tid på å spre seg. Gjør vi samme forsøk med en 30 cm lang stålstav, der $\kappa$ er omtrent $0{,}12$ cm²/s, blir halveringstiden nesten ni minutter. De ni minuttene gjelder avkjøling med to kalde ender. Varmer vi i stedet den ene enden, får vi andre randbetingelser. Tiden det tar å varme opp resten av staven, avhenger også av hva vi gjør med den andre enden.

Etter lang tid endrer temperaturen seg ikke lenger. Da er $u_{xx}=0$, og profilen er rett. Holder vi den ene enden varm og den andre kald, strømmer det hele tiden varme ut gjennom den kalde enden. Den holder seg kald bare hvis noe fjerner varmen der, for eksempel hånden din eller en kjøleblokk. Er den andre enden isolert, blir hele staven til slutt like varm som den varme enden. I en lang stav kan også luften langs siden fjerne mye varme. Det har vi sett bort fra i modellen.
