### Hva lover laboratoriet?

«Hvis rapporten ligger ute på nettsiden, er sperren av.» Tenk deg at du skal sjekke dette løftet for én rapport. Hva må du finne for å kunne si at laboratoriet har brutt det?

La $r$ stå for «rapporten ligger ute» og $u$ for «sperren er av». Vi skriver 1 for sant og 0 for usant. Hvis $s$ betyr at sperren er på, er $u$ det samme som $\neg s$, «sperren er ikke på». Løftet skrives $r\to u$, leses «hvis $r$, så $u$» og kalles en **implikasjon**.

| $r$ | $u$ | $r\to u$ | Hva ser vi? |
|:--:|:--:|:--:|:--|
| 0 | 0 | 1 | Rapporten er holdt tilbake med sperren på. |
| 0 | 1 | 1 | Rapporten er holdt tilbake selv om sperren er av. |
| 1 | 0 | 0 | Rapporten ligger ute med sperren på. Løftet er brutt. |
| 1 | 1 | 1 | Rapporten ligger ute med sperren av. |

De to første radene kan virke litt rare. Når rapporten ikke ligger ute, sier løftet ingenting om sperren. Begge radene er derfor forenlige med løftet. I logikk gir vi implikasjonen verdien 1 på disse radene.

Hvis vi vet at løftet holder, er $r$ **tilstrekkelig** for $u$. Det er nok å se rapporten på nettsiden for å vite at sperren er av. Samtidig er $u$ **nødvendig** for $r$. Sperren må være av for at rapporten skal ligge ute. Er det nok at sperren er av? Tenk på en rapport som fortsatt venter på godkjenning.

### Én pil eller to?

En **ekvivalens** leses «hvis og bare hvis» og krever at pilen går begge veier. Vi skriver $r\leftrightarrow u$. Da må $r$ og $u$ ha samme verdi. Hvilken av radene i tabellen går fra 1 til 0 hvis vi bytter ut enkeltpilen med en dobbeltpil?

Python har ikke en egen pil for implikasjon. Vi bruker at $r\to u$ betyr «$r$ er usann eller $u$ er sann», altså $\neg r\lor u$. Forutsi når du får `False` i siste kolonne. Kjør koden og bytt deretter ut `(not r) or u` med `r == u` for å prøve dobbeltpilen.

```{.pyodide-python}
#| label: discrete-logic-promise-table
for r in [False, True]:
    for u in [False, True]:
        print(r, u, (not r) or u)
```

::: {.reading-step title="Gå i dybden · Hele regelen for å legge ut en rapport"}
Laboratoriet vil også love at godkjente rapporter kommer ut så snart sperren er av. La $p$ og $q$ bety at henholdsvis Ada og Bo har godkjent. Som før betyr $r$ at rapporten ligger ute og $u$ at sperren er av. Vi antar at programmet har oppdatert nettsiden.

$$
r\leftrightarrow ((p\lor q)\land u).
$$

Fra venstre mot høyre leser vi at en rapport som ligger ute, har minst én godkjenning og er uten sperre. Fra høyre mot venstre leser vi at rapporten skal ligge ute så snart begge kravene er oppfylt.

Hvis bare Ada har godkjent og sperren er av, er høyresiden $(1\lor0)\land1=1$. Da må $r=1$. Ligger rapporten fortsatt i skuffen, bryter laboratoriet den andre retningen av løftet. Enkeltpilen $r\to u$ alene ville godtatt det.
:::

### Holder resonnementet?

Et **argument** består av noen påstander vi tar utgangspunkt i, kalt **premisser**, og en påstand vi mener følger av dem, kalt **konklusjonen**. Prøv dette argumentet.

1. Hvis rapporten ligger ute, er sperren av.
2. Rapporten ligger ute.
3. Altså er sperren av.

Et argument er **gyldig** når konklusjonen er sann i alle tilfeller der alle premissene er sanne. I tabellen må vi først beholde radene der $r\to u$ er 1. Så må vi beholde bare dem der $r$ også er 1. Nå står vi igjen med siste rad. Der er $u=1$, så argumentet holder.

Hva om vi vet at sperren er av og derfor tror rapporten ligger ute? Se på 01. Både $r\to u$ og $u$ er sanne, men $r$ er usann. En slik rad kalles et **moteksempel**. Én rad er nok til å vise at argumentet er ugyldig.

Når det første premisset er $r\to u$, har vi fire vanlige måter å fortsette på. Her betyr $\neg$ «ikke».

| Vi vet også | Vi vil slutte | Holder det? |
|:--|:--|:--|
| $r$ | $u$ | Ja. Dette kalles *modus ponens*. |
| $\neg u$ | $\neg r$ | Ja. Dette kalles *modus tollens*. |
| $u$ | $r$ | Nei. Rad 01 er et moteksempel. |
| $\neg r$ | $\neg u$ | Nei. Rad 01 er et moteksempel også her. |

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
Kall premissene $A$ og $B$ og konklusjonen $C$. Sett dem sammen til $(A\land B)\to C$. Pilen gir 0 bare når begge premissene er sanne og konklusjonen er usann. Det er akkurat det vi leter etter når vi prøver å finne et moteksempel.

Prøv det ugyldige argumentet fra tabellen. Sett $A=(r\to u)$, $B=u$ og $C=r$. På 01 får vi $(1\land1)\to0=0$. Bytter vi om $B$ og $C$, får vi i stedet modus ponens. Nå finnes det ingen rad som gir 0. Formelen er en tautologi akkurat når argumentet er gyldig.

Husk at gyldighet handler om hva som følger av premissene. Om laboratoriet faktisk holder løftet, må vi undersøke for seg.
:::

::: {.reading-step title="Gå i dybden · Ingen eller ikke begge? De Morgans lover"}

La $p$ bety at Ada har godkjent rapporten og $q$ at Bo har godkjent den. Hvis bare Ada har godkjent, er det sant at **ikke begge** har godkjent. Det ville derimot være feil å si at **ingen** har godkjent. Det samme skjer hvis bare Bo har godkjent.

De Morgans lover viser hvordan vi flytter «ikke» inn i en parentes. Tegnet $\equiv$ betyr at uttrykkene har samme verdi på hver eneste rad.

$$
\begin{aligned}
\neg(p\lor q)&\equiv\neg p\land\neg q,\\
\neg(p\land q)&\equiv\neg p\lor\neg q.
\end{aligned}
$$

Den første sier at begge godkjenningene mangler. Den andre sier at minst én mangler. Hvor mange ganger venter du at de to sidene i den første loven skal være like? `product` lager de fire mulige parene. Kjør koden, og bytt så om `or` og `and` for å sjekke den andre loven.

```{.pyodide-python}
#| label: discrete-logic-demorgan
from itertools import product

for p, q in product([False, True], repeat=2):
    venstre = not (p or q)
    hoyre = (not p) and (not q)
    print(p, q, venstre == hoyre)
```

:::

::: {.reading-step title="Gå i dybden · Fra logiske uttrykk til mengder"}
La $p$ og $q$ bety at henholdsvis Ada og Bo har godkjent rapporten. Skriv alle fire radene i rekkefølgen $(p,q)$. Ada har godkjent på radene $A=\{10,11\}$. Bo har godkjent på $B=\{01,11\}$.

- «Og» kalles **konjunksjon**. Begge godkjente på $A\cap B=\{11\}$.
- «Eller» kalles **disjunksjon**. Minst én godkjente på $A\cup B=\{01,10,11\}$.
- «Ikke» kalles **negasjon**. Utenfor unionen finner vi bare 00. Der har ingen godkjent.

Du kan tegne disse [mengdene](discrete-01-sets.qmd#sets) som to sirkler. Utenfor snittet ligger 00, 01 og 10. Det er nettopp radene der «ikke begge» er sant.
:::

I [kapittel 3](discrete-03-proof.qmd#quantifiers) ser vi på hva det vil si å kunne åpne alle filene i en mappe. Må det være samme program som åpner hver fil?
