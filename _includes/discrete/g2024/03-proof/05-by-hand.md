### Eksamenstrening på papir

Når du ser $\forall$, les «for alle». Når du ser $\exists$, les «det finnes minst én». Prøv å lese påstanden høyt før du leter etter et vitne eller et moteksempel. En liten tabell kan hjelpe deg å holde styr på hva du får velge først.

Oppgave 5–7 er valgfrie og hører til [fordypningen om bevis](#proofs). I oppgave 8 og 9 kan du følge pilene med blyanten. Velg **Sjekk** for å kontrollere tallene. Selve begrunnelsen skriver du på papiret.

#### 1. Rett domene

```{.math-exercise}
#| label: discrete-proof-hand-domain
#| field-labels: Antall vitner, Minste vitne
#| partial-credit: true
Domenet, altså tallene du kan velge $x$ fra, er alle heltall fra og med $-4$ til og med 4. Hvert tall som gjør $x^2>8$ sant, er et vitne. Hvor mange vitner finnes det? _[4] Hvilket er det minste? _[-4]
```

#### 2. Bytt rekkefølge

```{.math-exercise}
#| label: discrete-proof-hand-order
#| field-labels: Rader med vitne, Felles vitner
#| partial-credit: true
Både $x$ og $y$ velges fra $\{1,2,3,4\}$. La $P(x,y)$ bety at $x+y=5$. Tegn en tabell med en rad per $x$ og en kolonne per $y$. Hvor mange verdier av $x$ har minst én passende $y$? _[4] Hvor mange verdier av $y$ passer til alle $x$? _[0] Bruk kvantorer til å skrive «for hver $x$ finnes det en passende $y$» og «det finnes en $y$ som passer til alle $x$».
```

#### 3. Neger en implikasjon

```{.math-exercise}
#| label: discrete-proof-hand-negation
#| field-labels: Antall moteksempler, Minste moteksempel
#| partial-credit: true
La $n$ være et heltall fra og med 0 til og med 8. Påstanden er at for alle slike $n$ gjelder «hvis $n>2$, så er $n^2>16$», altså $n>2\to n^2>16$. Hva må til for at hele påstanden er usann? Skriv denne negasjonen uten å bruke pil. Hvor mange verdier av $n$ gir et moteksempel? _[2] Hva er det minste av disse tallene? _[3]
```

#### 4. Direkte bevis

```{.math-exercise}
#| label: discrete-proof-hand-direct
#| field-labels: Tall i parentesen
Velg et heltall $k$ og sett $n=2k+1$. Legg sammen $n$ og det neste oddetallet. Skriv summen som $2(2k+c)$. Hva er $c$? _[2] Hvorfor viser denne utregningen at summen alltid er partall?
```

#### 5. Bevis ved tilfeller

```{.math-exercise}
#| label: discrete-proof-hand-cases
#| field-labels: Rest ved partall, Rest ved oddetall
#| partial-credit: true
Vis at $n^2+n+2$ er partall for alle heltall $n$. Hvilken rest får du når du deler uttrykket på 2 med $n=2k$? _[0] Hvilken rest får du med $n=2k+1$? _[0] Forklar hvorfor disse to tilfellene dekker alle heltall.
```

#### 6. Kontraposisjon

```{.math-exercise}
#| label: discrete-proof-hand-contra
#| field-labels: Rest ved oddetall
La $n$ være et heltall. Vi vil vise at hvis $3n+4$ er partall, er også $n$ partall. Skriv den kontrapositive påstanden ved å bytte om forutsetning og konklusjon og negere begge. Sett så $n=2k+1$ for et heltall $k$. Hvilken rest får du når du deler $3n+4$ på 2? _[1] Forklar hvordan dette avgjør saken.
```

#### 7. Motsigelse

```{.math-exercise}
#| label: discrete-proof-hand-absurd
#| field-labels: Antall heltall
Anta at det finnes et heltall $n$ med $n^2=20$. La $\lvert n\rvert$ være avstanden fra $n$ til 0 på tallinjen. Hva skjer med kvadratet hvis $\lvert n\rvert\le4$? Hva hvis $\lvert n\rvert\ge5$? Forklar hvorfor du får en motsigelse i begge tilfeller. Hvor mange heltall oppfyller ligningen? _[0]
```

#### 8. Lokalt valg

```{.math-exercise}
#| label: discrete-proof-hand-reach
#| field-labels: Med utgang, Kan nå 4
#| partial-credit: true
Du kan stå på ett av fire steder, kalt tilstand 1, 2, 3 og 4. Hvert steg følger én av pilene $1\to2$, $2\to1$, $3\to2$, $3\to4$ og $4\to3$. Det finnes ingen andre piler. Hvor mange tilstander har minst én pil ut? _[4] Fra hvor mange kan du nå 4 på null eller flere steg? _[2] Tegn en ring rundt en gruppe tilstander du aldri kommer ut av.
```

#### 9. Fra start til mål

```{.math-exercise}
#| label: discrete-proof-arrows
#| field-labels: Antall startformater
En fil kan skifte format bare langs pilene $A\to B$, $B\to A$, $C\to D$ og $D\to C$. Fra hvor mange av de fire formatene kan du nå $D$ med høyst to steg? _[2] Tell også med et startformat der du allerede er i mål.
```
