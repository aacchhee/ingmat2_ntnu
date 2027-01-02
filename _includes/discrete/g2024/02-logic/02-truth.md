### Hvilke rapporter skal ut på nettsiden?

Vi skal rette et program som legger ut laboratorierapporter. Vi skriver tre svar i rekkefølgen $(p,q,s)$. Har Ada godkjent? Har Bo godkjent? Er sperren på? Skriv `1` for ja og `0` for nei. Rapporten skal ut når minst én har godkjent og sperren er av.

Før du leser koden, lag din egen fasit. Skriv de åtte radene fra `000` til `111`. Stryk først alle som slutter på `1`. De har sperre. Stryk så raden der ingen har godkjent og sperren er av. Hvilke rader står igjen?

Du har nå laget en **sannhetstabell**. Hver rad beskriver ett mulig tilfelle.

Med «eller» ($\lor$), «og» ($\land$) og «ikke» ($\neg$) blir kravet $K=(p\lor q)\land\neg s$. Programmet bruker $F=p\lor(q\land\neg s)$. Legg til én kolonne for hva programmet skal gjøre ($K$) og én for hva det faktisk gjør ($F$). Skriv `1` for «legg ut» og `0` for «hold tilbake». Marker alle forskjellene. Du kan sjekke dem i [sannhetstabellen](#statements).

### Når betyr to uttrykk det samme? {#equivalence}

Se på kolonnene for $K$ og $F$. På rad `100` har bare Ada godkjent rapporten, og sperren er av. Begge kolonnene viser `1`. Slår du på sperren, får du rad `101`. Nå viser $K$ og $F$ forskjellige svar.

To uttrykk er **logisk ekvivalente** når kolonnene deres er like på **alle** rader. Vi skriver da $\equiv$ mellom uttrykkene. Rad `101` er nok til å vise at $K$ og $F$ ikke er ekvivalente.

Kan vi skrive en regel på to ulike måter og likevel få samme svar hver gang? Det skjer ofte når vi skal si at noe *ikke* har skjedd.

### De Morgans lover · «Ingen» eller «ikke begge»? {#de-morgan}

Nå ser vi bare på godkjenningene. Vi legger sperren til side en stund. Da har vi to utsagn igjen, «Ada har godkjent» ($p$) og «Bo har godkjent» ($q$).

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

Vi prøver den første loven. Med to utsagn får vi fire rader. Vi leser dem i rekkefølgen $(p,q)$, så når bare Ada har godkjent, får vi rad `10`. Hva tror du de to sidene vil gi på den raden?

Vi bruker `product` fra `itertools` til å gå gjennom det kartesiske produktet $\{0,1\}\times\{0,1\}$. Det gir de fire parene `00`, `01`, `10` og `11`. Python bruker `False` for `0` og `True` for `1`. Med `int` får vi sifrene tilbake i tabellen.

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

Les rad `10`. Det er usant at ingen har godkjent, så både V og H er `0`. Derfor står det `True` under «Like?». Når alle fire radene gir `True` i siste kolonne, har vi sjekket den første loven for alle mulige verdier av $p$ og $q$.

I logikk skriver vi testen «Like?» med en **dobbeltpil**. Vi leser $V\leftrightarrow H$ som «$V$ hvis og bare hvis $H$». Dobbeltpilen forteller om verdiene er like på én rad. For å skrive $V\equiv H$ må vi ha fått `True` på alle radene.

**Prøv en feil.** Bytt bare `and` med `or` på linjen med `hoyre`. Hvilke rader tror du får `False` i siste kolonne nå? Kjør og forklar én av dem med navnene Ada og Bo. En rad der svarene er ulike, kalles et **moteksempel**. Én slik rad er nok til å avkrefte en ekvivalens.

**Prøv den andre loven.** Behold endringen på høyre side. Bytt nå `or` med `and` på linjen med `venstre`. Hva forteller den siste kolonnen deg?

::: {.reading-step title="Gå i dybden · Hele regelen med en dobbeltpil"}
Hvordan får vi med både når en rapport skal ligge ute og når den skal holdes tilbake? La $r$ bety «rapporten ligger ute» og $s$ bety «sperren er på». Når nettsiden er oppdatert, skal dette være sant på hver rad.

$$
r\leftrightarrow ((p\lor q)\land\neg s).
$$

Les fra venstre mot høyre. Ligger rapporten ute, må minst én ha godkjent den og sperren være av. Les så den andre veien. Er begge kravene oppfylt, skal rapporten faktisk ligge ute. En godkjent rapport som blir liggende i skuffen selv om sperren er av, bryter den siste delen av regelen.
:::

::: {.reading-step title="Gå i dybden · Fra logiske uttrykk til mengder"}
La $p$ og $q$ bety at henholdsvis Ada og Bo har godkjent rapporten. Skriv alle fire radene i rekkefølgen $(p,q)$. Ada har godkjent på radene $A=\{10,11\}$. Bo har godkjent på $B=\{01,11\}$.

- «Og» kalles **konjunksjon**. Begge godkjente på $A\cap B=\{11\}$.
- «Eller» kalles **disjunksjon**. Minst én godkjente på $A\cup B=\{01,10,11\}$.
- «Ikke» kalles **negasjon**. Utenfor unionen finner vi bare `00`. Der har ingen godkjent.

Du kan tegne disse [mengdene](discrete-01-sets.qmd#sets) som to sirkler. Utenfor snittet ligger `00`, `01` og `10`. Det er nettopp radene der «ikke begge» er sant.
:::

### Fra sannhetstabell til disjunktiv normalform (DNF) {#dnf}

Ta med sperren igjen. Nå leser vi hver rad som $(p,q,s)$. På arket ditt står det tre rader der rapporten skal ut, nemlig `010`, `100` og `110`. Kan vi bruke dem til å skrive en ny formel som er logisk ekvivalent med kravet $K$?

Begynn med `010`. For å treffe akkurat denne raden må $p$ være usann, $q$ sann og $s$ usann. Da får vi

$$
\neg p\land q\land\neg s.
$$

Hver av de tre delene er en **literal**, altså en variabel eller en variabel med «ikke» foran. Binder vi literalene sammen med «og», må alle tre stemme. Endrer du ett eneste siffer, blir leddet usant.

Vi gjør det samme for de andre radene der rapporten skal ut. Det holder å treffe én av radene, så vi setter «eller» mellom leddene.

$$
\begin{aligned}
K\equiv{}&(\neg p\land q\land\neg s)\\
&\lor(p\land\neg q\land\neg s)\\
&\lor(p\land q\land\neg s).
\end{aligned}
$$

En «eller»-liste av slike «og»-ledd kalles **disjunktiv normalform** (DNF). Her har vi ett ledd for hver sann rad, og hvert ledd inneholder alle tre variablene. Da har vi **full DNF**.

Hvorfor kan vi skrive $\equiv$? Formelen gir `1` på akkurat de samme tre radene som $K$. På de fem andre radene gir begge `0`.

::: {.reading-step title="Gå i dybden · Kan to ledd treffe samme rad?"}
Den korte regelen $(p\land\neg s)\lor(q\land\neg s)$ har to ledd. Det første godtar både `100` og `110`. Det andre godtar `010` og `110`.

På `110` får vi altså $1\lor1=1$. Rapporten legges ut én gang. «Eller» avgjør om minst ett ledd passer, uansett hvor mange som passer. Dermed dekker den korte regelen akkurat de samme tre radene som full DNF.
:::

### Hvordan vet vi at rettelsen virker?

De tre leddene i full DNF svarer til radene `010`, `100` og `110`. Vi legger disse radene i en mengde vi kaller `ja`. Da har vi en fasit som vi kan beholde mens vi endrer programmet.

Nå har vi tre plasser i stedet for to. Det kartesiske produktet $\{0,1\}^3$ gir oss alle ordnede tripler av nuller og enere. Produktregelen gir $2\cdot2\cdot2=8$ rader.

I Python går funksjonen `product` fra `itertools` gjennom det kartesiske produktet, én rad om gangen. Med `repeat=3` bruker vi den samme listen på alle tre plassene. For eksempel får vi `(False, True, False)` for rad `010`. Når `rad in ja` sjekker om raden står i fasiten, regner Python denne raden som lik `(0, 1, 0)`.

Programmet skriver ut en rad bare hvis svaret fra `publiser` er ulikt (`!=`) det vi ventet. Hvilke rader tror du kommer? Kjør først med feilen. Flytt så parentesene i `publiser` og kjør på nytt. La `ja` stå uendret. Hva forteller det deg om de seks andre radene hvis utskriften blir tom?

```{.pyodide-python}
#| label: discrete-logic-repair
#| task: "Sammenlign funksjonen med alle åtte radene, rett publiseringsregelen og begrunn at alle opprinnelig riktige rader er bevart."
#| feedback-policy: discrete-investigation
from itertools import product

def publiser(p, q, s):
    return p or (q and not s)  # Her er det en feil.

ja = {(0, 1, 0), (1, 0, 0), (1, 1, 0)}
for rad in product([False, True], repeat=3):
    p, q, s = rad
    krav = rad in ja
    if publiser(p, q, s) != krav:
        print(rad, "skal gi", krav)
```

Et ledd er **overflødig** hvis du kan fjerne det uten å endre svaret på noen rad. Etter rettelsen kan du prøve å legge til `or (p and q and not s)`. Er dette leddet overflødig? Hva ville skjedd med `110` om du fjernet det siste leddet i full DNF ovenfor?

::: {.reading-step title="Gå i dybden · Hvor få prøver er nok?"}
Tenk deg nå at du bare kan se hva programmet svarer. Du får prøve en eldre versjon. Du kan velge en rad og se om rapporten legges ut. Du vet at programmet bruker én av tre regler.

- A har den gamle feilen. Ada kan godkjenne alene selv med sperre, $p\lor(q\land\neg s)$.
- B følger kravet. Én godkjenning holder så lenge sperren er av, $(p\lor q)\land\neg s$.
- C er strengere. Begge må godkjenne, og sperren må være av, $(p\land q)\land\neg s$.

Prøv først **`101`**. Bare Ada har godkjent, og sperren er på. Et ja avslører A. Får du nei, kan det fortsatt være både B og C. Hva skiller dem? Slå av sperren og behold Adas godkjenning. Da får vi **`100`**, som er nok for B, men for lite for C.

| Regel | `101` | `100` |
|:--|:--:|:--:|
| A | ja | ja |
| B | nei | ja |
| C | nei | nei |

Nå har hver regel sitt eget svarpar. En enkelt prøve kan bare gi ja eller nei, så i verste fall trenger vi to. Det er forutsetningen om akkurat disse tre reglene som gjør to prøver nok. Skal vi kontrollere en helt ukjent funksjon av tre [biter](discrete-01-sets.qmd#bits), kan feilen ligge på hvilken som helst av de åtte radene.
:::

::: {.reading-step title="Gå i dybden · Nøkkel eller kort ved en maskin"}
En maskin kan startes med nøkkel ($a$) eller adgangskort ($b$). Uansett hva du bruker, skal et vern være lukket ($v$) før maskinen starter. Vi sammenligner to regler på papiret.

Vi skriver `1` når nøkkelen er satt inn, kortet er lest av eller vernet er lukket, på hver sin plass i $(a,b,v)$. Bruk både nøkkel og kort mens vernet er åpent. Det gir `110`.

- Med $(a\lor b)\land v$ får vi $(1\lor1)\land0=0$. Maskinen står.
- Med $a\lor(b\land v)$ får vi $1\lor(1\land0)=1$. Nøkkelen omgår kontrollen av vernet.

Ta bort nøkkelen. Nå gir begge regler `0`. Med lukket vern er de også alltid enige. De eneste forskjellene oppstår med åpent vern og nøkkel, altså både på `100` og `110`. Her betyr siste siffer `0` at vernet er åpent. I rapporteksemplet var det `1` som betydde at vi måtte stoppe.
:::

Hittil har vi sammenlignet to uttrykk på alle radene. I [Gyldige argumenter](#arguments) skal vi bruke tabellen til å svare på et annet spørsmål. Hvis vi vet at rapporten ligger ute, hva kan vi da si om sperren?
