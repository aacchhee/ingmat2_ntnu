### Hvilke bestillinger kan verkstedet ta imot?

Du kan bestille en plate i stål, glass eller tre. Overflaten kan være matt eller blank. Du kan også velge om platen skal varmebehandles. Vi skriver én bestilling som `(materiale, overflate, varme)`. For eksempel betyr `("stål", "matt", True)` en matt stålplate med varmebehandling. Skriv `False` på siste plass hvis platen ikke skal varmebehandles.

Verkstedet har to krav. Blanke plater må varmebehandles. Treplater tåler aldri varmebehandling. En bestilling er tillatt når den oppfyller begge kravene.

### Lag din egen oversikt

1. Hvor mange bestillinger kan du skrive ned før du tar hensyn til kravene? Bruk produktregelen og gang sammen antall valg for materiale, overflate og varmebehandling. Tegn gjerne ett rutenett med varme og ett uten, med materialer langs den ene kanten og overflater langs den andre.
2. Marker bestillingene som bryter det første kravet i én farge og dem som bryter det andre i en annen. Kan en rute få begge farger? Hvilke bestillinger bryter minst ett krav? De utgjør unionen av de to mengdene med regelbrudd.
3. Skriv de tillatte bestillingene i en mengde du kaller `krav`. Les så koden. Hvilken bestilling tror du programmet vil behandle feil?

### Sammenlign med verkstedets logg

En bestilling er en ordnet trippel med ett valg fra hver av de tre listene. `product` fra `itertools` går gjennom det kartesiske produktet av listene. `set` samler alle triplene i mengden `U`. `set()` er en tom mengde. `logg.add` legger til bestillinger som programmet godkjenner. I løkken står `m`, `o` og `v` for materiale, overflate og varmebehandling. `==` betyr «lik», `!=` betyr «ulik», og `or` og `and` betyr «eller» og «og».

Skriv inn `krav` og finn både bestillingene som urettmessig får ja og dem som urettmessig får nei. Du kan bruke `-` til å sammenligne mengdene i hver retning.

```{.pyodide-python}
#| label: discrete-sets-orders
#| task: "Sammenlign godkjente bestillinger med to krav. Finn begge typer avvik og rett én delregel uten å endre universet."
#| feedback-policy: discrete-investigation
from itertools import product

U = set(product(["stål", "glass", "tre"],
                ["matt", "blank"], [False, True]))
logg = set()
for m, o, v in U:
    if (o == "matt" or v) and (m != "tre" or v):
        logg.add((m, o, v))
print(sorted(logg))
# Lag mengden krav. Sammenlign med logg.
```

Vis en medelev ett avslag og én godkjenning som er feil. Bruk `krav ^ logg` for å få alle bestillingene som er med i bare én av mengdene. Det er den symmetriske differansen. Rett én del av regelen og sammenlign igjen. Hva kunne du ha oversett hvis du bare hadde kontrollert antallet?

Bytt roller og legg til et nytt materiale som tåler varme. Bli enige om hvilke bestillinger det skal være lov å gjøre før dere prøver koden.

::: {.reading-step title="Gå i dybden · Kan vi finne feilen fra loggen alene?"}
Tenk deg at verkstedet bare har fått bestillinger på stål og glass denne måneden. Den som skrev koden, kan ha tenkt «tre skal aldri varmebehandles» eller «tre skal alltid varmebehandles». For stål og glass spiller forskjellen ingen rolle. Begge regler passer med hele månedsloggen.

Prøv å bestille en matt treplate uten varme. Siden overflaten er matt, er det bare regelen om tre vi prøver nå. Den første regelen tillater bestillingen, den andre avviser den. Denne ene prøven skiller altså de to forklaringene som hele månedsloggen lot stå åpne.
:::
