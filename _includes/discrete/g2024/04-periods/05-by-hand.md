### Eksamenstrening på papir

I en divisjon kan du sjekke svaret ved å gange tilbake og legge til resten. I en oppgave med et minne eller en klokke kan du tegne en ring. Skriv opp stegene fram til første retur og se om perioden stemmer med regnestykket.

Begynn gjerne med 1–3 og 6. Oppgave 5 er en ekstra utfordring. Velg **Sjekk** når du er ferdig, og behold utregningen slik at du kan forklare den for en annen.

#### 1. Del et negativt tall på 7

```{.math-exercise}
#| label: discrete-periods-hand-division
#| field-labels: Kvotient, Rest
#| partial-credit: true
Skriv $-53$ som 7 ganger et heltall pluss en rest. Resten skal være fra 0 til 6.

$-53=7\,\cdot$ _[-8] $+$ _[3]
```

#### 2. Primfaktorer

```{.math-exercise}
#| label: discrete-periods-hand-primes
#| field-labels: Største felles divisor, Minste felles multiplum
#| partial-credit: true
Skriv 84 og 90 som produkter av primtall på papir. Bruk dem til å finne de to svarene.

Største felles divisor, det største tallet som deler både 84 og 90: _[6]
Minste felles multiplum, det minste positive tallet som er delelig med begge: _[1260]
```

Gang de to svarene med hverandre og sammenlign med $84\cdot90$. Hvorfor går det slik?

#### 3. Euklids algoritme

```{.math-exercise}
#| label: discrete-periods-hand-gcd
#| vecdir: row
#| field-labels: Rest 1, Rest 2, Rest 3, Rest 4, Rest 5, Rest 6, Største felles divisor
#| partial-credit: true
Bruk Euklids algoritme på 47 og 18. Del først 47 på 18. Del så 18 på resten du fikk, og fortsett på samme måte til resten er 0.

Skriv restene i den rekkefølgen du får dem.

vec[11,7,4,3,1,0]
Største felles divisor av 47 og 18: _[1]
```

#### 4. Hvor mange pakker?

```{.math-exercise}
#| label: discrete-periods-hand-linear
#| field-labels: Små pakker, Store pakker
#| partial-credit: true
Du trenger nøyaktig 35 skruer. De selges i små pakker med 14 og store pakker med 21.

$14x+21y=35$

Hvor mange pakker kjøper du av hver type?

Små pakker, $x=$ _[1]
Store pakker, $y=$ _[1]
```

Hvordan vet du at dette er den eneste løsningen?

#### 5. Kun positive løsninger

```{.math-exercise}
#| label: discrete-periods-hand-positive
#| mode: set
#| field-labels: Verdier av x
#| partial-credit: true
Finn alle løsninger av $5x+7y=71$ der både $x$ og $y$ er positive heltall.

Hvilke verdier kan $x$ ha? Skriv dem med komma mellom.

$x\in\{$ __[3, 10] $\}$
```

Finn $y$ for hver $x$. Hvordan vet du at du har funnet alle?

#### 6. Klokka går rundt

```{.math-exercise}
#| label: discrete-periods-hand-modular
#| field-labels: Hele døgn, Timer i tillegg, Klokkeslett
#| partial-credit: true
En test starter klokka 19 og varer i 32 timer.

32 timer er _[1] døgn og _[8] timer.
Klokka er _[3] når testen slutter. Skriv timetallet fra 0 til 23.
```

#### 7. Perioden i et lager

```{.math-exercise}
#| label: discrete-periods-hand-return
#| vecdir: row
#| field-labels: Felt etter steg 1, Felt etter steg 2, Felt etter steg 3, Steg til første retur
#| partial-credit: true
Et minne har 28 felt med numre fra 0 til 27. Etter felt 27 kommer felt 0. Du starter i felt 4 og går ti felt fram i hvert steg.

Hvilke felt lander du på i de tre første stegene?

vec[14,24,6]
Hvor mange steg tar det før du er tilbake i felt 4 for første gang? _[14]
```

#### 8. Samtidige starter

```{.math-exercise}
#| label: discrete-periods-hand-times
#| field-labels: Første felles start, Minutter mellom felles starter
#| partial-credit: true
Program 1 starter 3 minutter etter midnatt og deretter hvert 14. minutt. Program 2 starter 9 minutter etter midnatt og deretter hvert 22. minutt.

Starttidene er $3+14i$ og $9+22j$ minutter etter midnatt, der $i$ og $j$ er $0,1,2,\ldots$

De starter samtidig for første gang _[31] minutter etter midnatt.
Etter det går det _[154] minutter mellom hver gang de starter samtidig.
```

Kan du flytte den ene planen ett minutt slik at programmene aldri starter samtidig? Begrunn svaret.

#### 9. En negativ verdi

```{.math-exercise}
#| label: discrete-periods-negative
#| field-labels: Kvotient, Rest
#| partial-credit: true
Skriv $-17$ som 5 ganger et heltall pluss en rest. Resten skal være fra 0 til 4.

$-17=5\,\cdot$ _[-4] $+$ _[3]
```
