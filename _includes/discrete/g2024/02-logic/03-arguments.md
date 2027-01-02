### Hva kan vi vite når en rapport ligger ute?

Ada og Bo vil bare legge ut en rapport når minst én av dem har godkjent den og sperren er av. Nå skal du sjekke én del av regelen. De lover at **hvis rapporten ligger ute på nettsiden, så er sperren av**. Hva må du se for å kunne si at de har brutt løftet?

La $r$ stå for «rapporten ligger ute» og $u$ for «sperren er av». Vi skriver `1` for sant og `0` for usant. Legg merke til at $u=1$ betyr at sperren er **av**. Hvis vi bruker $s$ for «sperren er på», kan vi skrive $u$ som $\neg s$. Tegnet $\neg$ betyr «ikke».

Løftet skrives $r\to u$, leses «hvis $r$, så $u$» og kalles en **implikasjon**.

| $r$ | $u$ | $r\to u$ | Hva ser vi? |
|:--:|:--:|:--:|:--|
| `0` | `0` | `1` | Rapporten er holdt tilbake med sperren på. |
| `0` | `1` | `1` | Rapporten er holdt tilbake selv om sperren er av. |
| `1` | `0` | `0` | Rapporten ligger ute med sperren på. Løftet er brutt. |
| `1` | `1` | `1` | Rapporten ligger ute med sperren av. |

De to første radene kan virke litt rare. Når rapporten ikke ligger ute, sier løftet ingenting om sperren. Begge radene er derfor forenlige med løftet. I logikk gir vi implikasjonen verdien `1` på disse radene.

Hvis vi vet at løftet holder, er $r$ **tilstrekkelig** for $u$. Det er nok å se rapporten på nettsiden for å vite at sperren er av. Samtidig er $u$ **nødvendig** for $r$. Sperren må være av for at rapporten skal ligge ute. Er det nok at sperren er av? Tenk på en rapport som fortsatt venter på godkjenning.

### Holder resonnementet?

Et **argument** består av noen påstander vi tar utgangspunkt i, kalt **premisser**, og en påstand vi mener følger av dem, kalt **konklusjonen**. Prøv dette argumentet.

1. Hvis rapporten ligger ute, er sperren av.
2. Rapporten ligger ute.
3. Altså er sperren av.

Et argument er **gyldig** når konklusjonen er sann i alle tilfeller der alle premissene er sanne. Her trenger vi bare å sjekke radene der begge premissene er sanne. Behold først radene der $r\to u$ er `1`. Av disse beholder vi dem der $r$ også er `1`. Nå står vi igjen med siste rad. Der er $u=1$, så argumentet holder.

Hva om vi vet at sperren er av og derfor tror rapporten ligger ute? Se på rad `01`. Vi leser sifrene i rekkefølgen $(r,u)$, så rapporten er holdt tilbake selv om sperren er av. Både $r\to u$ og $u$ er sanne, men $r$ er usann. En slik rad kalles et **moteksempel**. Én rad er nok til å vise at argumentet er ugyldig.

### Finn moteksempler i Python

Vi kan la Python lete etter en rad der begge premissene er sanne og konklusjonen er usann. For å teste løftet $r\to u$ bruker vi at det bare brytes når rapporten ligger ute og sperren er på. I alle andre tilfeller er enten $r$ usann eller $u$ sann. Det skriver vi som `(not r) or u`.

Vi prøver først argumentet «Rapporten ligger ute, altså er sperren av». I koden er `lofte` det første premisset og `r` det andre. Med `not u` ber vi om at konklusjonen skal være usann. Hvor mange moteksempler tror du løkken finner?

```{.pyodide-python}
#| label: discrete-logic-promise-table
antall = 0
for r in [False, True]:
    for u in [False, True]:
        lofte = (not r) or u
        if lofte and r and not u:
            print("Moteksempel", int(r), int(u))
            antall += 1
print("Antall moteksempler", antall)
```

Når telleren viser 0, har løkken prøvd alle fire radene uten å finne et moteksempel. Bytt nå bare betingelsen etter `if` til `lofte and u and not r`. Nå prøver du å slutte fra «sperren er av» til «rapporten ligger ute». Hvilken rad finner du? Forklar med egne ord hvorfor rapporten kan ha blitt holdt tilbake.

### Hvilke slutninger holder?

Når det første premisset er $r\to u$, har vi fire vanlige måter å fortsette på. Her betyr $\neg$ «ikke».

| Vi vet også | Vi vil slutte | Holder det? |
|:--|:--|:--|
| $r$ | $u$ | Ja. Dette kalles *modus ponens*. |
| $\neg u$ | $\neg r$ | Ja. Dette kalles *modus tollens*. |
| $u$ | $r$ | Nei. Rad `01` er et moteksempel. |
| $\neg r$ | $\neg u$ | Nei. Rad `01` er et moteksempel også her. |

Les den andre raden med ord. Sperren er på. Hvis rapporten lå ute, ville løftet vært brutt. Når vi forutsetter at løftet holder, må rapporten derfor være holdt tilbake.

::: {.reading-step title="Gå i dybden · Kan vi snu pilen ved en maskin?"}
La $S$ bety at maskinen går, og $V$ at vernet er lukket. Sikkerhetskravet er $S\to V$. Se for deg at vernet er lukket, men at ingen har trykket på startknappen. Da er $(S,V)=(0,1)$.

Kravet gir $\neg S\lor V=1\lor1=1$. Den omvendte påstanden $V\to S$ gir $\neg V\lor S=0\lor0=0$. Et lukket vern er ingen garanti for at motoren går.

Derimot kan vi både snu pilen og nekte begge utsagnene. Da får vi $\neg V\to\neg S$. Med åpent vern må maskinen stå. Begge formuleringene har akkurat samme brudd, nemlig en maskin som går med åpent vern.
:::

::: {.reading-step title="Gå i dybden · To andre gyldige slutninger"}

**Kjedeslutning.** Hvis rapporten ligger ute ($r$), er sperren av ($u$). Hvis sperren er av, viser panelet grønt lys ($x$). Da vet vi at lyset er grønt hvis rapporten ligger ute. Fra $r\to u$ og $u\to x$ følger $r\to x$.

**Disjunktiv syllogisme.** Ada ($p$) eller Bo ($q$) har godkjent rapporten, kanskje begge. Det skriver vi $p\lor q$. Ada har ikke godkjent ($\neg p$). Hvem står igjen? Det må være Bo ($q$). Merk at hvis Ada *har* godkjent, vet vi fortsatt ikke om Bo også har gjort det.

:::

::: {.reading-step title="Gå i dybden · Når er en formel alltid sann?"}
En formel som er sann på alle rader, kalles en **tautologi**, for eksempel $r\lor\neg r$. En formel som er usann på alle rader, kalles en **kontradiksjon**, for eksempel $r\land\neg r$. Andre formler, som $r\to u$, kan være både sanne og usanne avhengig av raden.

:::

::: {.reading-step title="Gå i dybden · Slik tester du et helt argument med én formel"}
Tenk på et argument med to premisser. Kall dem $A$ og $B$ og konklusjonen $C$. Sett dem sammen til $(A\land B)\to C$. Pilen gir `0` bare når begge premissene er sanne og konklusjonen er usann. Det er akkurat det vi leter etter når vi prøver å finne et moteksempel.

Prøv påstanden om at rapporten må ligge ute når sperren er av. Sett $A=(r\to u)$, $B=u$ og $C=r$. På `01` får vi $(1\land1)\to0=0$. Bytter vi om $B$ og $C$, får vi i stedet modus ponens. Nå finnes det ingen rad som gir `0`. Formelen er en tautologi akkurat når argumentet er gyldig.

Husk at gyldighet handler om hva som følger av premissene. Om programmet faktisk holder løftet til Ada og Bo, må vi undersøke for seg.
:::

Vi har brukt ett moteksempel til å vise at en slutning kan slå feil. I [kapittel 3](discrete-03-proof.qmd#quantifiers) kan du prøve det samme med to programmer. Hvis du får åpnet alle filene i en mappe, følger det da at ett av programmene kan åpne alle filene alene?
