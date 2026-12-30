### Hvilke rapporter skal ut på nettsiden?

Vi skal rette et program som legger ut laboratorierapporter. Vi skriver tre svar i rekkefølgen $(p,q,s)$. Har Ada godkjent? Har Bo godkjent? Er sperren på? Skriv 1 for ja og 0 for nei. Rapporten skal ut når minst én har godkjent og sperren er av.

Før du leser koden, lag din egen fasit. Skriv de åtte radene fra 000 til 111. Stryk først alle som slutter på 1. De har sperre. Stryk så raden der ingen har godkjent og sperren er av. Hvilke rader står igjen?

Du har nå laget en **sannhetstabell**. Hver rad beskriver ett mulig tilfelle.

Med «eller» ($\lor$), «og» ($\land$) og «ikke» ($\neg$) blir kravet $K=(p\lor q)\land\neg s$. Programmet bruker $F=p\lor(q\land\neg s)$. Legg til én kolonne for hva programmet skal gjøre ($K$) og én for hva det faktisk gjør ($F$). Skriv 1 for «legg ut» og 0 for «hold tilbake». Marker alle forskjellene. Du kan sjekke dem i [sannhetstabellen](#statements).

### Fra én rad til en hel regel

Tenk deg at vi bare hadde tabellen. Går det an å skrive en formel ut fra den? Begynn med 010. For å treffe akkurat denne raden må $p$ være usann, $q$ sann og $s$ usann. Da får vi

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

Tegnet $\equiv$ betyr at uttrykkene gir samme svar på alle rader. En «eller»-liste av slike «og»-ledd kalles **disjunktiv normalform** (DNF). Her har vi én gruppe med alle variablene for hver sann rad. Da kaller vi det **full DNF**.

::: {.reading-step title="Gå i dybden · Kan to ledd treffe samme rad?"}
Den korte regelen $(p\land\neg s)\lor(q\land\neg s)$ har to ledd. Det første godtar både 100 og 110. Det andre godtar 010 og 110.

På 110 får vi altså $1\lor1=1$. Rapporten legges ut én gang. «Eller» avgjør om minst ett ledd passer, uansett hvor mange som passer. Dermed dekker den korte regelen akkurat de samme tre radene som full DNF.
:::

### Hvordan vet vi at rettelsen virker?

De tre leddene i full DNF svarer til radene 010, 100 og 110. Vi legger disse radene i en mengde vi kaller `ja`. Da har vi en fasit som vi kan beholde mens vi endrer programmet.

Hvor får vi alle radene fra? Vi velger én verdi for Ada, én for Bo og én for sperren. Hver gang velger vi mellom 0 og 1. Mengden av alle radene er det **kartesiske produktet** $\{0,1\}\times\{0,1\}\times\{0,1\}$, som vi kan skrive kortere som $\{0,1\}^3$. Hver rad er en ordnet trippel, for eksempel $(0,1,0)$. Produktregelen forteller hvor mange det er, nemlig $2\cdot2\cdot2=8$.

I Python går funksjonen `product` fra `itertools` gjennom det kartesiske produktet, én rad om gangen. Med `repeat=3` bruker vi den samme listen på alle tre plassene. For eksempel får vi `(False, True, False)` for rad 010. Når `rad in ja` sjekker om raden står i fasiten, regner Python denne raden som lik `(0, 1, 0)`.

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

Et ledd er **overflødig** hvis du kan fjerne det uten å endre svaret på noen rad. Etter rettelsen kan du prøve å legge til `or (p and q and not s)`. Er dette leddet overflødig? Hva ville skjedd med 110 om du fjernet det siste leddet i full DNF ovenfor?

::: {.reading-step title="Gå i dybden · Hvor få prøver er nok?"}
Tenk deg nå at du bare kan se hva programmet svarer. Du får prøve en eldre versjon. Du kan velge en rad og se om rapporten legges ut. Du vet at programmet bruker én av tre regler.

- A har den gamle feilen. Ada kan godkjenne alene selv med sperre, $p\lor(q\land\neg s)$.
- B følger kravet. Én godkjenning holder så lenge sperren er av, $(p\lor q)\land\neg s$.
- C er strengere. Begge må godkjenne, og sperren må være av, $(p\land q)\land\neg s$.

Prøv først **101**. Bare Ada har godkjent, og sperren er på. Et ja avslører A. Får du nei, kan det fortsatt være både B og C. Hva skiller dem? Slå av sperren og behold Adas godkjenning. Da får vi **100**, som er nok for B, men for lite for C.

| Regel | 101 | 100 |
|:--|:--:|:--:|
| A | ja | ja |
| B | nei | ja |
| C | nei | nei |

Nå har hver regel sitt eget svarpar. En enkelt prøve kan bare gi ja eller nei, så i verste fall trenger vi to. Det er forutsetningen om akkurat disse tre reglene som gjør to prøver nok. Skal vi kontrollere en helt ukjent funksjon av tre [biter](discrete-01-sets.qmd#bits), kan feilen ligge på hvilken som helst av de åtte radene.
:::

::: {.reading-step title="Gå i dybden · Nøkkel eller kort ved en maskin"}
En maskin kan startes med nøkkel ($a$) eller adgangskort ($b$). Uansett hva du bruker, skal et vern være lukket ($v$) før maskinen starter. Vi sammenligner to regler på papiret.

Vi skriver 1 når nøkkelen er satt inn, kortet er lest av eller vernet er lukket, på hver sin plass i $(a,b,v)$. Bruk både nøkkel og kort mens vernet er åpent. Det gir 110.

- Med $(a\lor b)\land v$ får vi $(1\lor1)\land0=0$. Maskinen står.
- Med $a\lor(b\land v)$ får vi $1\lor(1\land0)=1$. Nøkkelen omgår kontrollen av vernet.

Ta bort nøkkelen. Nå gir begge regler 0. Med lukket vern er de også alltid enige. De eneste forskjellene oppstår med åpent vern og nøkkel, altså både på 100 og 110. Her betyr siste siffer 0 at vernet er åpent. I rapporteksemplet var det 1 som betydde at vi måtte stoppe.
:::
