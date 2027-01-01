### Eksamenstrening på papir

Når du ser $\forall$, les «for alle». Når du ser $\exists$, les «det finnes minst én». Prøv å lese påstanden høyt før du leter etter et vitne eller et moteksempel.

Oppgave 5–7 er valgfrie og hører til [fordypningen om bevis](#proofs). I oppgave 4–6 skriver du inn et uttrykk med $k$. Skriv `2*k` for $2k$ og `k^2` for $k^2$. Selve begrunnelsen skriver du på papir.

#### 1. Rett domene

```{.math-exercise}
#| label: discrete-proof-hand-domain
#| mode: set
#| field-labels: Vitner
#| partial-credit: true
Domenet er tallene du kan velge $x$ fra. Her er det alle heltall fra og med $-4$ til og med 4.

Et tall som gjør $x^2>8$ sant, kaller vi et vitne. Hvilke vitner finnes det? Skriv dem med komma mellom.

Vitner: __[-4, -3, 3, 4]
```

#### 2. Bytt rekkefølge

Både $x$ og $y$ velges fra $\{1,2,3,4\}$. La $P(x,y)$ bety at $x+y=5$. Skriv 1 i ruten når $P(x,y)$ er sann, og 0 når den er usann.

::: {.answer-table style="--columns: 5"}
```{.math-exercise}
#| label: discrete-proof-hand-order
#| field-labels: x er 1 og y er 1, x er 1 og y er 2, x er 1 og y er 3, x er 1 og y er 4, x er 2 og y er 1, x er 2 og y er 2, x er 2 og y er 3, x er 2 og y er 4, x er 3 og y er 1, x er 3 og y er 2, x er 3 og y er 3, x er 3 og y er 4, x er 4 og y er 1, x er 4 og y er 2, x er 4 og y er 3, x er 4 og y er 4
#| partial-credit: true
$x\backslash y$ $1$ $2$ $3$ $4$
$1$ _[0] _[0] _[0] _[1]
$2$ _[0] _[0] _[1] _[0]
$3$ _[0] _[1] _[0] _[0]
$4$ _[1] _[0] _[0] _[0]
```
:::

Har hver rad minst én 1-er? Finnes det én kolonne med bare 1-ere? Skriv de to spørsmålene som påstander med $\forall$ og $\exists$. Hvilken av dem er sann?

#### 3. Neger en implikasjon

```{.math-exercise}
#| label: discrete-proof-hand-negation
#| mode: set
#| field-labels: Moteksempler
#| partial-credit: true
Påstanden er at $n>2\to n^2>16$ for alle heltall $n$ fra og med 0 til og med 8.

Hvilke verdier av $n$ er moteksempler? Skriv dem med komma mellom.

Moteksempler: __[3, 4]
```

Skriv negasjonen av hele påstanden på papir, uten å bruke pil. Passer moteksemplene dine i den?

#### 4. Direkte bevis

```{.math-exercise}
#| label: discrete-proof-hand-direct
#| vars: k
#| field-labels: Det neste oddetallet, Uttrykket i parentesen
#| partial-credit: true
Et oddetall kan skrives som $n=2k+1$, der $k$ er et heltall.

Skriv det neste oddetallet med $k$.

$n+2=$ __[2*k+3]

Legg sammen de to tallene og sett 2 utenfor parentes.

$n+(n+2)=2\,\cdot\,($ __[2*k+2] $)$
```

Hvorfor viser dette at summen alltid er et partall?

#### 5. Bevis ved tilfeller

```{.math-exercise}
#| label: discrete-proof-hand-cases
#| vars: k
#| field-labels: Parentesen når n er partall, Parentesen når n er oddetall
#| partial-credit: true
Vi vil vise at $n^2+n+2$ er et partall for alle heltall $n$. Sett inn for $n$ og sett 2 utenfor parentes.

**Når $n$ er et partall,** er $n=2k$.

$n^2+n+2=2\,\cdot\,($ __[2*k^2+k+1] $)$

**Når $n$ er et oddetall,** er $n=2k+1$.

$n^2+n+2=2\,\cdot\,($ __[2*k^2+3*k+2] $)$
```

Hvorfor er beviset ferdig når du har sett på disse to tilfellene?

#### 6. Kontraposisjon

```{.math-exercise}
#| label: discrete-proof-hand-contra
#| vars: k
#| field-labels: Uttrykket i parentesen
La $n$ være et heltall. Vi vil vise at hvis $3n+4$ er et partall, så er $n$ et partall.

Skriv først den kontrapositive påstanden på papir. Den handler om hva som skjer når $n$ er et oddetall.

Sett så inn $n=2k+1$.

$3n+4=2\,\cdot\,($ __[3*k+3] $)+1$
```

Hva forteller dette om $n$ når $3n+4$ er et partall?

#### 7. Motsigelse

```{.math-exercise}
#| label: discrete-proof-hand-absurd
#| field-labels: Største kvadrat, Minste kvadrat
#| partial-credit: true
Anta at $n$ er et heltall med $n^2=20$. Avstanden fra $n$ til 0 på tallinjen er $|n|$.

Hvis $|n|\le4$, er $n^2$ høyst _[16]
Hvis $|n|\ge5$, er $n^2$ minst _[25]
```

Hvorfor kan $n^2$ ikke bli 20 i noen av tilfellene? Skriv konklusjonen.

#### 8. Lokalt valg

```{.math-exercise}
#| label: discrete-proof-hand-reach
#| mode: set
#| field-labels: Tilstander med en pil ut, Tilstander som kan nå 4
#| partial-credit: true
Du står i én av fire tilstander, 1, 2, 3 eller 4. I hvert steg følger du en av disse pilene.

$1\to2,\qquad 2\to1,\qquad 3\to2,\qquad 3\to4,\qquad 4\to3$

Tegn pilene. Skriv svarene med komma mellom tallene.

Hvilke tilstander har minst én pil ut? __[1, 2, 3, 4]
Fra hvilke tilstander kan du komme til tilstand 4? Ta med 4, for der er du allerede framme. __[3, 4]
```

Tegn en ring rundt tilstandene du aldri kommer ut av når du først er der. Hvordan henger ringen sammen med svaret ditt?

#### 9. Fra start til mål

```{.math-exercise}
#| label: discrete-proof-arrows
#| mode: set
#| vars: A, B, C, D
#| field-labels: Startformater
#| partial-credit: true
En fil kan skifte format bare langs disse pilene.

$A\to B,\qquad B\to A,\qquad C\to D,\qquad D\to C$

Fra hvilke formater kan du komme til $D$ med høyst to steg? Ta også med formatet der du allerede er i mål. Skriv store bokstaver med komma mellom. __[C, D]
```
