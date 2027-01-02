### Tell mellomrommene

Tegn fem prikker på en linje. Hvor mange skritt tar det å gå fra den første til den siste? Vi trenger svaret både når vi måler langs en stav og når vi følger en slede med et kamera.

Vi deler en stav på 4 cm i fire like lange biter. Vi måler ved begge ender og i hvert delepunkt.

![](/_includes/pde/g2024/02-grid/grid-points.svg){fig-alt="Fem målepunkter fra 0 til 4 cm med fire mellomrom på én cm." width=510}

Fem målepunkter gir fire mellomrom. Når vi deler en stav med lengde $L$ i $n$ like lange intervaller, får vi $n+1$ punkter og avstanden $h=L/n$ mellom naboene. Hele samlingen av punkter kaller vi et **gitter**.

Tenk deg så at prikkene er fem bilder av sleden, tatt med jevne mellomrom fra 0 til 0,4 s. Da er tiden mellom bildene $0{,}4/4=0{,}1$ s. På staven er $h$ en avstand i centimeter. For sleden er $h$ et tidsrom i sekunder.

### Legg til målepunkter

`np.linspace` fordeler et gitt antall punkter jevnt mellom to ender. Prøv først fem punkter og deretter ni.

```{.pyodide-python}
#| label: pde-grid-measuring-points
import numpy as np

L = 4
antall_punkter = 5
x = np.linspace(0, L, antall_punkter)
print("Posisjoner i cm:", x)
print("Avstand i cm:", x[1] - x[0])
```

Ni punkter gir åtte mellomrom. Hvert mellomrom er nå en halv centimeter. Husk at `x[1]` er det andre punktet fordi Python teller fra null.

Hva blir tiden mellom bildene hvis vi tar ni bilder i samme tidsrom? I neste fane skal vi bruke avstanden mellom målinger til å finne både temperaturendring per centimeter og fart i meter per sekund.
