### Hva kan vi vite når en rapport ligger ute?

Ada og Bo vil bare legge ut en rapport når minst én av dem har godkjent den og sperren er av. Nå skal du sjekke én del av regelen. De lover at **hvis rapporten ligger ute på nettsiden, så er sperren av**. Hva må du se for å kunne si at de har brutt løftet?

La $r$ stå for «rapporten ligger ute» og $u$ for «sperren er av». Vi skriver 1 for sant og 0 for usant. Legg merke til at $u=1$ betyr at sperren er **av**. Hvis $s$ betyr «sperren er på», er $u$ det samme som $\neg s$.

Løftet skrives $r\to u$, leses «hvis $r$, så $u$» og kalles en **implikasjon**.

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
Så langt har vi bare sjekket at en sperret rapport blir holdt tilbake. Hvordan får vi med både godkjenningene og løftet om at rapporten faktisk kommer ut når alt er i orden? La $p$ og $q$ bety at henholdsvis Ada og Bo har godkjent. Som før betyr $r$ at rapporten ligger ute og $u$ at sperren er av. Vi antar at programmet har oppdatert nettsiden.

$$
r\leftrightarrow ((p\lor q)\land u).
$$

Fra venstre mot høyre leser vi at en rapport som ligger ute, har minst én godkjenning og er uten sperre. Fra høyre mot venstre leser vi at rapporten skal ligge ute så snart begge kravene er oppfylt.

Hvis bare Ada har godkjent og sperren er av, er høyresiden $(1\lor0)\land1=1$. Da må $r=1$. Ligger rapporten fortsatt i skuffen, har programmet brutt den andre delen av regelen. Enkeltpilen $r\to u$ alene ville godtatt det.
:::

### Holder resonnementet?

Et **argument** består av noen påstander vi tar utgangspunkt i, kalt **premisser**, og en påstand vi mener følger av dem, kalt **konklusjonen**. Prøv dette argumentet.

1. Hvis rapporten ligger ute, er sperren av.
2. Rapporten ligger ute.
3. Altså er sperren av.

Et argument er **gyldig** når konklusjonen er sann i alle tilfeller der alle premissene er sanne. I tabellen må vi først beholde radene der $r\to u$ er 1. Så må vi beholde bare dem der $r$ også er 1. Nå står vi igjen med siste rad. Der er $u=1$, så argumentet holder.

Hva om vi vet at sperren er av og derfor tror rapporten ligger ute? Se på rad 01. Vi leser sifrene i rekkefølgen $(r,u)$, så rapporten er holdt tilbake selv om sperren er av. Både $r\to u$ og $u$ er sanne, men $r$ er usann. En slik rad kalles et **moteksempel**. Én rad er nok til å vise at argumentet er ugyldig.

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
Tenk på et argument med to premisser. Kall dem $A$ og $B$ og konklusjonen $C$. Sett dem sammen til $(A\land B)\to C$. Pilen gir 0 bare når begge premissene er sanne og konklusjonen er usann. Det er akkurat det vi leter etter når vi prøver å finne et moteksempel.

Prøv påstanden om at rapporten må ligge ute når sperren er av. Sett $A=(r\to u)$, $B=u$ og $C=r$. På 01 får vi $(1\land1)\to0=0$. Bytter vi om $B$ og $C$, får vi i stedet modus ponens. Nå finnes det ingen rad som gir 0. Formelen er en tautologi akkurat når argumentet er gyldig.

Husk at gyldighet handler om hva som følger av premissene. Om programmet faktisk holder løftet til Ada og Bo, må vi undersøke for seg.
:::

### De Morgans lover · «Ingen» eller «ikke begge»? {#de-morgan}

Vi har sett på hva vi kan slutte når en rapport ligger ute. Nå skal vi sjekke hva to beskjeder om godkjenning betyr. La $p$ bety «Ada har godkjent» og $q$ bety «Bo har godkjent».

Tenk deg at bare Ada har godkjent rapporten. Da er «ikke begge har godkjent» sant. Ville du også sagt at «ingen har godkjent»?

- **Ingen har godkjent.** Det er usant at Ada eller Bo har godkjent. Med andre ord mangler både Adas og Bos godkjenning.
- **Ikke begge har godkjent.** Det er usant at Ada og Bo begge har godkjent. Da mangler minst én av godkjenningene.

Hver beskjed kan altså sies på to måter. Med symboler får vi **De Morgans lover**. Her betyr $\neg$ «ikke», $\lor$ «eller» og $\land$ «og».

$$
\begin{aligned}
\neg(p\lor q)&\equiv\neg p\land\neg q,\\
\neg(p\land q)&\equiv\neg p\lor\neg q.
\end{aligned}
$$

Se hva som skjer når vi flytter «ikke» inn i parentesen. Vi nekter hvert utsagn for seg, og «eller» og «og» bytter plass.

### Sjekk en ekvivalens med en sannhetstabell i Python

Tegnet $\equiv$ sier at venstre og høyre side gir samme sannhetsverdi på **alle** rader. Da er uttrykkene **logisk ekvivalente**. Vi prøver den første loven. Når bare Ada har godkjent, får vi rad 10. Hva tror du de to sidene vil gi på den raden?

Vi bruker `product` fra `itertools` til å gå gjennom det kartesiske produktet $\{0,1\}\times\{0,1\}$. Det gir de fire parene 00, 01, 10 og 11. Python bruker `False` for 0 og `True` for 1. Med `int` får vi sifrene tilbake i tabellen.

`not` betyr «ikke», `or` betyr «eller» og `and` betyr «og». Tegnet `==` sammenligner verdiene. Kjør koden og sammenlign kolonnene V (venstre side) og H (høyre side).

```{.pyodide-python}
#| label: discrete-logic-demorgan
from itertools import product

print("p q   V H   Like?")
for p, q in product([False, True], repeat=2):
    venstre = not (p or q)
    hoyre = (not p) and (not q)
    print(int(p), int(q), " ", int(venstre), int(hoyre), " ", venstre == hoyre)
```

Les rad 10. Det er usant at ingen har godkjent, så både V og H er 0. Derfor står det `True` under «Like?». Når alle fire radene gir `True` i siste kolonne, har vi sjekket den første loven for alle mulige verdier av $p$ og $q$.

**Prøv en feil.** Bytt bare `and` med `or` på linjen med `hoyre`. Hvilke rader tror du får `False` i siste kolonne nå? Kjør og forklar én av dem med navnene Ada og Bo. Ett slikt moteksempel er nok til å avkrefte en ekvivalens.

**Prøv den andre loven.** Behold endringen på høyre side. Bytt nå `or` med `and` på linjen med `venstre`. Hva forteller den siste kolonnen deg?

::: {.reading-step title="Gå i dybden · Fra logiske uttrykk til mengder"}
La $p$ og $q$ bety at henholdsvis Ada og Bo har godkjent rapporten. Skriv alle fire radene i rekkefølgen $(p,q)$. Ada har godkjent på radene $A=\{10,11\}$. Bo har godkjent på $B=\{01,11\}$.

- «Og» kalles **konjunksjon**. Begge godkjente på $A\cap B=\{11\}$.
- «Eller» kalles **disjunksjon**. Minst én godkjente på $A\cup B=\{01,10,11\}$.
- «Ikke» kalles **negasjon**. Utenfor unionen finner vi bare 00. Der har ingen godkjent.

Du kan tegne disse [mengdene](discrete-01-sets.qmd#sets) som to sirkler. Utenfor snittet ligger 00, 01 og 10. Det er nettopp radene der «ikke begge» er sant.
:::

Vi har brukt ett moteksempel til å vise at en slutning kan slå feil. I [kapittel 3](discrete-03-proof.qmd#quantifiers) kan du prøve det samme med to programmer. Hvis du får åpnet alle filene i en mappe, følger det da at ett av programmene kan åpne alle filene alene?
