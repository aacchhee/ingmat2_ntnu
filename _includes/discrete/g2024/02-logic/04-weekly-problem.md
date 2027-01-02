### Hvilke målinger skal vi ta vare på?

Før du kan stole på en måling, må du sjekke instrumentet mot en kjent verdi. Det kalles å kalibrere det. I denne oppgaven godtar vi to ulike metoder for kalibrering. Det holder at minst én av kalibreringene fortsatt er gyldig. I tillegg må målingen ligge innenfor området instrumentet er laget for. Når begge kravene er oppfylt, skal målingen lagres i arkivet. Ellers skal den forkastes.

Vi skriver en rad som $(a,b,g)$. De to første plassene forteller om henholdsvis første og andre kalibrering er gyldig. Den siste forteller om målingen er innenfor området. Skriv `1` for ja og `0` for nei. Legg merke til at en ener på siste plass nå er godt nytt. På `011` er altså bare den andre kalibreringen gyldig, og målingen er innenfor området.

### Før du kjører programmet

1. Skriv regelen med «og», «eller» og parenteser. Lag en sannhetstabell med alle åtte radene. Hvorfor er $g$ nødvendig for arkivering? Er det nok å vite at $a$ er sann?
2. Skriv ett «og»-ledd for hver rad du vil arkivere. Bruk alle tre bokstavene i hvert ledd, med «ikke» foran hver bokstav som har verdien `0` i raden. Sett «eller» mellom leddene. Dette gir en [full DNF](#dnf) du kan bruke som en uavhengig kontroll av koden.
3. Les `arkiver`. Finn én rad du tror programmet behandler feil, og én som det fortsatt må godta etter at du retter feilen.

### Prøv alle åtte radene

Løkken bruker `product` fra `itertools` til å gå gjennom det kartesiske produktet av svarene for $a$, $b$ og $g$. Med to muligheter på hver plass får vi åtte ordnede tripler. Her betyr `False` `0` og `True` `1`. Legg til en variabel `krav` i løkken og bruk formelen din til å gi den en verdi. Skriv bare ut rader der programmet og regelen gir ulike svar (`svar != krav`). Rett så funksjonen med så liten endring som mulig. La kontrollen stå og kjør på nytt. Hva viser utskriften nå?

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

### Må vi ta med begge kalibreringene i et eget ledd?

En kollega vil føye til «eller $a\land b$» på slutten av den rettede regelen. En annen foreslår «eller $a\land b\land g$». Prøv forslagene hver for seg. Forklar muntlig hvilket forslag som endrer avgjørelsen. Vis til en bestemt rad eller forklar hvorfor alle radene er uendret.

Skriv til slutt ned hva du tenker om dette argumentet. «Alle arkiverte målinger er innenfor området. Denne målingen er innenfor området. Altså ble den arkivert.» De to første setningene er premissene, altså det vi tar for gitt. Den siste er konklusjonen. Skriv dem med symboler. Kan begge premissene være sanne mens konklusjonen er usann? Bruk svaret til å avgjøre om [argumentet er gyldig](#arguments).
