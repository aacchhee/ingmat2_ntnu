### Fra tre forslag til en finere inndeling

Forsøkene tyder på at $k$ ligger nær $0{,}10$. Vi kan undersøke mange verdier og beholde den beste. Dette er [gittersøk](optimisation-01-search.qmd#grid-or-random) i én variabel. Vi sammenligner med `least_squares` i SciPy. Den starter med et forslag og forbedrer det i flere steg.

### Gi Python avvikene

Funksjonen `avvik` skal returnere **ett tall per måling**. SciPy kvadrerer og summerer selv. Den sender inn en listeformet verdi selv når vi bare leter etter ett tall. Derfor henter vi $k$ med `forslag[0]`.

I `minimize` var `svar.fun` verdien av målfunksjonen. I `least_squares` inneholder `svar.fun` derimot ett avvik per måling. Derfor bruker vi `sum(svar.fun**2)` for å få kvadratsummen.

```{.pyodide-python}
#| label: optimisation-models-least-squares-fit
import numpy as np
from scipy.optimize import least_squares

t = np.array([0, 5, 10, 15, 20])
maalt = np.array([80, 57, 42, 33, 28])
def avvik(forslag):
    k = forslag[0]
    return 20 + 60*np.exp(-k*t) - maalt

# Sammenlign 20 rater på gitteret.
beste = 0.01
for k in np.linspace(0.01, 0.20, 20):
    if sum(avvik([k])**2) < sum(avvik([beste])**2):
        beste = k
print("Best på gitteret:", round(beste, 5))

# La SciPy lete også mellom gitterpunktene.
svar = least_squares(avvik, [0.05], bounds=(0, np.inf))
print("Beregningen lyktes:", svar.success)
if svar.success:
    print("Tilpasset rate:", round(svar.x[0], 5))
    print("Kvadratsum:", round(sum(svar.fun**2), 3))
```

### Hvor mye kan vi stole på svaret?

Gittersøket prøver bare multipler av $0{,}01$. SciPy kan også prøve verdier mellom dem. Endre startforslaget `[0.05]` til `[0.15]` og sammenlign. Begge startpunktene gir $k\approx 0{,}10002$ per minutt. For andre modeller kan ulike startpunkter gi ulike lokale minima.

Hva betyr $k\approx 0{,}10$ per minutt for kaffen? Hvert minutt ganges forskjellen til rommet med $e^{-k}\approx 0{,}90$. Forskjellen blir altså omtrent 10 prosent mindre hvert minutt. I starten synker temperaturen omtrent $60k\approx 6$ grader per minutt, og forskjellen halveres på omtrent $\ln(2)/k\approx 7$ minutter.

Grensen `(0, np.inf)` lar oss prøve alle ikke-negative rater, også grensetilfellet $k=0$ uten avkjøling. Med $k\approx 0{,}10$ har vi etter ti minutter omtrent $60e^{-1}\approx 22$ grader igjen av forskjellen til rommet. Sammenlign med målingen ved ti minutter. Sjekk både avvikene og om raten er tillatt. I neste kapittel undersøker vi hvordan slike krav begrenser hvilke løsninger vi kan velge.
