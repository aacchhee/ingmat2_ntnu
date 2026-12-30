### Ett steg til er ikke alltid nok

Hva gjør du hvis mottakeren ikke kan åpne filen du sender? Kanskje du kan lagre den i et annet format. Nå følger vi én fil. Bokstavene A, B, C og D er navn på fire mulige formater for denne filen.

Filen er i format A, og mottakeren trenger D. Hver pil nedenfor viser én omforming programmet ditt kan gjøre. To piler mellom A og B betyr at du kan gå begge veier. Dette er alle mulighetene.

$$
A \rightleftarrows B\qquad C\rightleftarrows D
$$

Følg pilene med fingeren fra A. Først må du til B. Derfra har du bare én mulighet, nemlig å gå tilbake til A. Uansett hvor lenge du fortsetter, er du i mengden $\{A,B\}$. Dermed kan du aldri ende i D.

Formatet du er i nå, kaller vi en **tilstand**. Hver pil er et **lovlig steg**. Fra hver tilstand kan vi ta et steg. Likevel finnes det startsteder der vi aldri kommer til målet. Hvilket annet startformat enn A gjør det umulig å nå D? Regn D som nådd hvis du allerede starter der.

### Hva undersøker programmet?

La oss sjekke om vi alltid har et valg. For hvert format skal det finnes minst ett format vi kan gå direkte til. La $f$ være startformatet og $g$ det neste formatet. Begge velges blant A, B, C og D. Vi skriver $T(f,g)$ når det går en pil fra $f$ til $g$.

Med $\forall$ for «for hvert» og $\exists$ for «det finnes minst ett» blir påstanden $\forall f\,\exists g\,T(f,g)$. Den sier ingenting om hvor vi havner etter flere steg.

I `piler` står startformatet først i hvert par. `lovlig(f, g)` sjekker om paret er med. Den ytre `for`-løkken prøver hvert startformat etter tur. `any` leter etter minst én pil fra dette formatet. Skriv ned de fire svarene du venter før du kjører koden.

```{.pyodide-python}
#| label: discrete-proof-actions
formater = ["A", "B", "C", "D"]
piler = {("A", "B"), ("B", "A"), ("C", "D"), ("D", "C")}

def lovlig(fra, til):
    return (fra, til) in piler

for f in formater:
    print(f, any(lovlig(f, g) for g in formater))
```

Fjern `("B", "A")` og kjør på nytt. Hvilket format mangler nå en utgang? Sett pilen tilbake. Legg så til `("B", "C")` og kjør en gang til. Sammenlign utskriften med den første du fikk. Kan du nå tegne en vei fra A til D?

Når alle fire svarene er `True`, har vi et bevis for at det alltid finnes et neste steg i denne modellen. Vi har faktisk sjekket alle mulige startformater. Om programmet i virkeligheten støtter flere formater eller mangler en av pilene, kan vi ikke lese ut av koden. Da må vi sjekke listen mot programmet som gjør om filene.

I [kapittel 5](discrete-05-graphs.qmd#search) leter vi systematisk etter en vei helt fram til målet.

### Hva må til for å avkrefte «alle»?

Nå går vi tilbake til den opprinnelige [filtabellen](#quantifiers). A, B og C er igjen tre forskjellige filer. X leser bare A og B, og Y leser bare B og C. Hver fil har en rad og hvert program en kolonne.

Et **domene** er mengden av verdier vi kan velge en variabel fra. Vi velger filen $f$ fra $F=\{A,B,C\}$ og programmet $p$ fra $P=\{X,Y\}$. Vi skriver $f\in F$ for «$f$ er en av filene i $F$». Påstanden $L(f,p)$ betyr at $p$ kan lese $f$.

Et **vitne** er et konkret valg som viser at noe finnes. For fil A er X et vitne. Skal vi avkrefte «hver fil har en leser», må vi finne én fil uten noen leser. Da får vi en hel rad med nuller.

Å si at en påstand ikke er sann, kalles å **negere** den. Vi skriver $\neg$ for «ikke» og $\equiv$ når to uttrykk sier det samme.

$$
\neg(\forall f\in F\,\exists p\in P\,L(f,p))
\equiv \exists f\in F\,\forall p\in P\,\neg L(f,p).
$$

Hvordan avkrefter vi «ett program kan lese alt»? Da må hvert program mislykkes med minst én fil. Vi trenger en null i hver kolonne. Det kan godt være forskjellige filer. X mislykkes med C, og Y med A.

$$
\neg(\exists p\in P\,\forall f\in F\,L(f,p))
\equiv \forall p\in P\,\exists f\in F\,\neg L(f,p).
$$

Når vi flytter «ikke» forbi en kvantor, bytter vi $\forall$ med $\exists$ eller omvendt. Rekkefølgen på variablene er den samme.

::: {.reading-step title="Gå i dybden · Hva står egentlig i en rad?"}
Raden for fil A sier «X kan lese A eller Y kan lese A». Hvis dette er usant, må begge forsøk mislykkes. Vi skriver $\lor$ for «eller» og $\land$ for «og». Med [De Morgans lover](discrete-02-logic.qmd#de-morgan) får vi

$$
\neg(L(A,X)\lor L(A,Y))\equiv\neg L(A,X)\land\neg L(A,Y).
$$

Det er derfor «det finnes en leser» blir til «alle leserne mislykkes» når vi nekter påstanden.

Vi kan også samle alle parene som virker i én mengde. Da får vi **relasjonen** $\{(A,X),(B,X),(B,Y),(C,Y)\}$. Den er en delmengde av det [kartesiske produktet](discrete-01-sets.qmd#bits) $F\times P$. Produktet inneholder alle seks mulige par av fil og program. Relasjonen inneholder bare de fire parene der programmet kan åpne filen. Det er denne relasjonen som ligger i `par` i kodeeksemplet med filene.
:::

::: {.reading-step title="Gå i dybden · Hva om mappen er tom?"}
Uten filer finnes det ingen fil som mangler en leser. Derfor er «hver fil har en leser» sann. I Python gir `all([])` verdien `True`. Spør vi derimot om det finnes en fil, mangler vi et vitne. `any([])` gir `False`.

Har vi fortsatt programmene X og Y, kan begge lese alle filene i den tomme mappen. Ingen fil gir dem problemer. Fjerner vi også programmene, finnes det ikke lenger noe program vi kan velge. Da er «det finnes et program som leser alle filene» usann, mens «hver fil har en leser» fortsatt er sann.
:::
