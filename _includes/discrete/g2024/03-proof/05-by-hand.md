### Eksamenstrening på papir

Vis med en tabell hvorfor rekkefølgen på to kvantorer kan endre svaret.

Start med oppgave 1–4. Bruk oppgave 8 til å øve på lovlige steg. Oppgave 5–7 er valgfrie og hører til [fordypningen om bevis](#proofs).

Skriv utregningen på papir før du velger **Sjekk**. Feltene kontrollerer tallene. Vis også resonnementet, og la en medelev etterprøve det uten å se feltene.

#### 1. Rett domene

```{.math-exercise}
#| label: discrete-proof-hand-domain
#| field-labels: Antall vitner, Minste vitne
#| partial-credit: true
La $D$ være heltallene fra $-4$ til 4. Hvor mange $x\in D$ oppfyller $x^2>8$? _[4] Hva er det minste vitnet? _[-4]
```

#### 2. Bytt rekkefølge

```{.math-exercise}
#| label: discrete-proof-hand-order
#| field-labels: Rader med vitne, Felles vitner
#| partial-credit: true
La $x,y\in\{1,2,3,4\}$ og $P(x,y)$ bety $x+y=5$. Tegn tabellen. Hvor mange $x$ har minst ett passende $y$? _[4] Hvor mange $y$ passer til alle $x$? _[0] Skriv begge påstandene med kvantorer.
```

#### 3. Neger en implikasjon

```{.math-exercise}
#| label: discrete-proof-hand-negation
#| field-labels: Antall moteksempler, Minste moteksempel
#| partial-credit: true
La $n$ være et heltall fra 0 til 8. Neger «for alle $n$ gjelder $n>2\to n^2>16$» uten å bruke implikasjon. Hvor mange moteksempler finnes? _[2] Hva er det minste? _[3]
```

#### 4. Direkte bevis

```{.math-exercise}
#| label: discrete-proof-hand-direct
#| field-labels: Tall i parentesen
La $n=2k+1$ være et oddetall. Skriv summen av $n$ og det neste oddetallet som $2(2k+c)$. Finn $c$ _[2]. Forklar hvorfor summen alltid er partall.
```

#### 5. Bevis ved tilfeller

```{.math-exercise}
#| label: discrete-proof-hand-cases
#| field-labels: Rest ved partall, Rest ved oddetall
#| partial-credit: true
Vis at $n^2+n+2$ er partall for alle heltall $n$. Sett inn først $n=2k$ og så $n=2k+1$. Hvilke rester får du ved divisjon med 2? _[0] og _[0]. Forklar hvorfor tilfellene dekker domenet.
```

#### 6. Kontraposisjon

```{.math-exercise}
#| label: discrete-proof-hand-contra
#| field-labels: Rest ved oddetall
Bevis at hvis $3n+4$ er partall, er heltallet $n$ partall. Skriv den kontrapositive påstanden. Hvilken rest får $3n+4$ ved divisjon med 2 når $n=2k+1$? _[1]
```

#### 7. Motsigelse

```{.math-exercise}
#| label: discrete-proof-hand-absurd
#| field-labels: Antall heltall
Anta at et heltall $n$ oppfyller $n^2=20$. Vis hvorfor både $\lvert n\rvert\le4$ og $\lvert n\rvert\ge5$ leder til motsigelse. Hvor mange heltall oppfyller ligningen? _[0]
```

#### 8. Lokalt valg

```{.math-exercise}
#| label: discrete-proof-hand-reach
#| field-labels: Med utgang, Kan nå 4
#| partial-credit: true
De eneste overgangene er $1\to2$, $2\to1$, $3\to2$, $3\to4$ og $4\to3$. Hvor mange av de fire tilstandene har et lovlig steg? _[4] Hvor mange når 4 på null eller flere steg? _[2] Tegn en mengde du aldri kommer ut av.
```

#### 9. Fra start til mål

```{.math-exercise}
#| label: discrete-proof-arrows
#| field-labels: Antall startformater
De eneste pilene er $A\to B$, $B\to A$, $C\to D$ og $D\to C$. Fra hvor mange startformater kan vi nå $D$ med høyst to steg, medregnet null steg? _[2]
```
