### Ett steg til er ikke alltid nok

Du har en fil i format A. Den som skal åpne filen, trenger format D. Du har et program som kan gjøre om filer mellom fire formater. Hver pil viser én omforming programmet kan gjøre. Det finnes ingen andre muligheter.

$$
A \rightleftarrows B\qquad C\rightleftarrows D
$$

Følg pilene med fingeren fra A. Først må du til B. Derfra har du bare én mulighet, nemlig å gå tilbake til A. Uansett hvor lenge du fortsetter, er du i mengden $\{A,B\}$. Dermed kan du aldri ende i D.

Formatet du er i nå, kaller vi en **tilstand**. Hver pil er et **lovlig steg**. Fra hver tilstand kan vi ta et steg. Likevel finnes det startsteder der vi aldri kommer til målet. Hvilke andre startsteder enn A gjelder det her?

### Hva undersøker programmet?

La $T(f,g)$ bety at vi kan gå direkte fra format $f$ til format $g$. Spørsmålet om det alltid finnes et neste steg, skriver vi $\forall f\,\exists g\,T(f,g)$. Med ord sier vi at for hvert format $f$ finnes det minst ett format $g$ vi kan gå til.

I koden velger `for`-løkken et startformat. `any` leter etter minst én pil fra dette formatet. Skriv ned de fire svarene du venter før du kjører koden.

```{.pyodide-python}
#| label: discrete-proof-actions
formater = ["A", "B", "C", "D"]
piler = {("A", "B"), ("B", "A"), ("C", "D"), ("D", "C")}

def lovlig(fra, til):
    return (fra, til) in piler

for f in formater:
    print(f, any(lovlig(f, g) for g in formater))
```

Fjern `("B", "A")`. Hvilket format mangler nå en utgang? Sett pilen tilbake. Legg så til `("B", "C")`. Sammenlign utskriften med den første du fikk. Kan du nå tegne en vei fra A til D?

Vi kan sjekke alle fire formater fordi vi har en fullstendig liste. Det gir et bevis for påstanden om neste steg i akkurat denne modellen. Om programmet i virkeligheten støtter flere formater eller mangler en av pilene, kan vi ikke lese ut av koden. Da må vi sjekke listen mot programmet som gjør om filene.

I [kapittel 5](discrete-05-graphs.qmd#search) leter vi systematisk etter en vei helt fram til målet.

### Hva må til for å avkrefte «alle»?

Tenk på [filtabellen](#quantifiers) med tre filer $F=\{A,B,C\}$ og to programmer $P=\{X,Y\}$. Et **domene** er mengden av verdier vi kan velge en variabel fra. Her velger vi $f$ fra $F$ og $p$ fra $P$. Vi skriver $L(f,p)$ når programmet kan lese filen.

Et **vitne** er et konkret valg som viser at noe finnes. For fil A er X et vitne. Skal vi avkrefte «hver fil har en leser», må vi finne én fil uten noen leser. Da får vi en hel rad med nuller. Med $\neg$ for «ikke» skriver vi det slik.

$$
\neg(\forall f\in F\,\exists p\in P\,L(f,p))
\equiv \exists f\in F\,\forall p\in P\,\neg L(f,p).
$$

Hvordan avkrefter vi «ett program kan lese alt»? Da må hvert program mislykkes med minst én fil. Vi trenger en null i hver kolonne. Det kan godt være forskjellige filer. X mislykkes med C, og Y med A.

$$
\neg(\exists p\in P\,\forall f\in F\,L(f,p))
\equiv \forall p\in P\,\exists f\in F\,\neg L(f,p).
$$

Tegnet $\equiv$ betyr at de to sidene sier det samme. Når vi flytter «ikke» forbi en kvantor, bytter vi $\forall$ med $\exists$ eller omvendt. Rekkefølgen på variablene er den samme.

::: {.reading-step title="Gå i dybden · Hva står egentlig i en rad?"}
For én fil A sier raden «X kan lese A eller Y kan lese A». Hvis dette er usant, må begge forsøk mislykkes. Med [De Morgans lover](discrete-02-logic.qmd#arguments) får vi

$$
\neg(L(A,X)\lor L(A,Y))\equiv\neg L(A,X)\land\neg L(A,Y).
$$

Det er derfor «det finnes en leser» blir til «alle leserne mislykkes» når vi nekter påstanden.

Vi kan også samle alle parene som virker i én mengde. Da får vi **relasjonen** $\{(A,X),(B,X),(B,Y),(C,Y)\}$. Den er en delmengde av $F\times P$, som inneholder alle seks mulige par. Det er denne relasjonen som ligger i `par` i kodeeksemplet med filene.
:::

::: {.reading-step title="Gå i dybden · Hva om mappen er tom?"}
Uten filer finnes det ingen fil som mangler en leser. Derfor er «hver fil har en leser» sann. I Python gir `all([])` verdien `True`. Spør vi derimot om det finnes en fil, mangler vi et vitne. `any([])` gir `False`.

Har vi fortsatt programmene X og Y, kan begge lese alle filene i den tomme mappen. Ingen fil gir dem problemer. Fjerner vi også programmene, finnes det ikke lenger noe program vi kan velge. Da er «det finnes et program som leser alle filene» usann, mens «hver fil har en leser» fortsatt er sann.
:::
