**Valgfri øving etter prosjektarbeidet.** Bruk ukas metode på et nytt problem.

### Målinger · Hvilke data skal arkiveres?

En måling skal arkiveres akkurat når minst én av to kalibreringer er gyldig og målingen ligger innenfor måleområdet. Kall kalibreringene $a,b$ og gyldig område $g$.

1. Skriv spesifikasjonen. Lag sannhetstabell og full DNF uten å lese programmet. Forklar hvorfor $g$ er nødvendig. Er $a$ tilstrekkelig?
2. Les koden. Finn først en rad som avslører feilen, og en rad som må fortsette å bli godkjent. Skriv inn din egen kontrollkolonne i løkken og skriv bare ut avvikene.
3. Rett med minst mulig endring. Behold kontrollkolonnen. Sammenlign alle radene på nytt.

```{.pyodide-python}
#| label: discrete-logic-archive
#| task: "Finn avvik mellom arkivkravet og programmet. Bruk DNF som uavhengig kontroll. Test også om et ledd er overflødig."
#| feedback-policy: discrete-investigation
from itertools import product

def arkiver(a, b, g):
    return (a and g) or (b and not g)

for a, b, g in product([False, True], repeat=3):
    svar = arkiver(a, b, g)
    print(a, b, g, svar)
```

**Forsvar endringen muntlig.** En kollega vil legge til leddet $a\land b$. En annen foreslår $a\land b\land g$. Hvilket forslag endrer beslutningen når leddet kobles til den rettede regelen med «eller»? Gi en rad eller en ekvivalens som begrunnelse.

**Skriv alene.** Vurder argumentet «Alle arkiverte målinger er innenfor området. Denne målingen er innenfor området. Altså ble den arkivert.» Skriv premisser og konklusjon med symboler og vis hvordan du avgjør gyldigheten.
