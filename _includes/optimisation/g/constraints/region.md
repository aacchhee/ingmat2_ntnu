### Fra sirkel til sirkelskive

Tenk deg nå at en båt kan legge til hvor som helst i et avgrenset område. Vi beholder hytta i $(1,2)$, men kan velge et punkt med $x^2+y^2\leq1$. Det nærmeste punktet på sirkelen er fremdeles best fordi hytta ligger utenfor skiven. Lå hytta i $(0,0)$, kunne vi derimot få avstand null midt i skiven.

Hva om vi i tillegg må holde oss til venstre for $y$-aksen og over $x$-aksen, med begge aksene tillatt? Da må $x\leq0$ og $y\geq0$. Tegn gjerne området før du kjører koden. Er det nærmeste punktet fra fane 5.3 fortsatt tillatt?

### Legg til krav i Python

`minimize` leter etter en liten verdi av funksjonen vi gir den. Her får funksjonene et punkt `p` som vi pakker ut med `x, y = p`. I `NonlinearConstraint` angir vi funksjonen som skal begrenses, deretter nedre og øvre grense. `bounds` gir egne grenser for $x$ og $y$. `None` betyr at vi lar den siden være fri.

```{pyodide-python}
#| label: opti-g-constraints-skive
from scipy.optimize import minimize, NonlinearConstraint

def til_hytta2(p):
    x, y = p
    return (x-1)**2 + (y-2)**2

def radius2(p):
    x, y = p
    return x**2 + y**2

skive = NonlinearConstraint(radius2, 0, 1)
grenser = [(None, 0), (0, None)]
start = [-0.5, 0.5]
svar = minimize(til_hytta2, start, constraints=[skive], bounds=grenser)
print("Beregningen lyktes:", svar.success)
if svar.success:
    print("Punkt:", svar.x)
    print("Kvadrert avstand:", svar.fun)
    print("Kvadrert radius:", radius2(svar.x))
```

### Sjekk svaret uten Python

Det beste tillatte punktet er $(0,1)$. Siden $x\leq0$, er $(x-1)^2$ minst 1. Siden $y\leq1$, er også $(y-2)^2$ minst 1. Punktet vårt gir nøyaktig 2 til sammen. Løseren bruker en toleranse. Derfor kan utskriften vise en kvadrert radius ørlite over 1 selv når `svar.success` er sann. Punktet $(0,1)$ oppfyller kravet nøyaktig.

Kravene $x\leq0$ og $x^2+y^2\leq1$ er oppfylt med likhet i dette punktet. Vi sier at de er **aktive**. Kravet $y\geq0$ er **inaktivt** fordi $y$ er strengt positiv. Prøv å bytte ut `grenser` med `[(None, None), (None, None)]`. Hvilket av punktene fra forrige fane finner du igjen?
