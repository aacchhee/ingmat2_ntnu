**Valgfri øving etter prosjektarbeidet.** Bruk ukas metode på et nytt problem.

### Kvalitetsrapporten · Hvor forsvant avviket?

Et laboratorium tilbyr to overflater, matt og blank, på tre materialer, stål, glass og tre. Hver bestilling har også et valg om varmebehandling. Skriv en bestilling som `(materiale, overflate, varme)`. Bruk `True` for varme.

1. Tell alle bestillingene med produktregelen. Tegn et rutenett med én rute per bestilling.
2. Blank overflate krever varme. Tre tåler aldri varme. Marker brudd på hvert krav i hver sin mengde. Hvilken bestilling bryter begge krav samtidig, hvis det finnes en slik bestilling?
3. Systemet nedenfor bruker én feil regel. Forutsi én feilklassifisering. Lag mengden av tillatte bestillinger fra rutenettet før du sammenligner.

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

**Lever til en medelev.** Vis ett feilaktig avslag og én feilaktig godkjenning, unionsområdet for regelbrudd og den symmetriske differansen før og etter retting. Forklar hvorfor en kontroll av antallet alene kan svikte. Bytt roller og prøv en ny materialtype som tåler varme.

::: {.reading-step title="Gå i dybden · Kan vi finne feilen fra loggen alene?"}
Fjern alle bestillinger med tre fra testdataene. Gi to ulike regler som passer like godt med det som står igjen. Hvilken enkeltbestilling ville du kreve i neste test?
:::
