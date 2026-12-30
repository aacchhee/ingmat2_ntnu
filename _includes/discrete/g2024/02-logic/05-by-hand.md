### Eksamenstrening på papir

Gi et moteksempel til et ugyldig argument. Pek ut premissene og konklusjonen.

Skriv utregningen på papir før du velger **Sjekk**. Feltene kontrollerer tallene. Vis også resonnementet, og la en medelev etterprøve det uten å se feltene.

#### 1. Fyll ut kolonnen

```{.math-exercise}
#| label: discrete-logic-hand-truth
#| field-labels: Rad 00, Rad 01, Rad 10, Rad 11
#| partial-credit: true
Regn ut $(p\lor q)\to\neg p$ i rekkefølgen $(p,q)=00,01,10,11$. Oppgi hver verdi som 0 eller 1. _[1] _[1] _[0] _[0]
```

#### 2. Nødvendig eller tilstrekkelig

```{.math-exercise}
#| label: discrete-logic-hand-necessary
#| field-labels: Brudd på første krav, Brudd på andre krav
#| partial-credit: true
Vi observerer $(p,q)$ som $00,01,01,10,11$. Hvor mange rader bryter «$p$ er tilstrekkelig for $q$»? _[1] Hvor mange bryter «$p$ er nødvendig for $q$»? _[2]
```

#### 3. De Morgans lover

```{.math-exercise}
#| label: discrete-logic-hand-laws
#| field-labels: Første antall, Andre antall
#| partial-credit: true
Lag alle fire rader for $p,q$. På hvor mange er $\neg(p\land q)$ sann? _[3] På hvor mange er $\neg p\land\neg q$ sann? _[1] Skriv en ekvivalent formel for den første med bare negasjoner av enkeltvariabler.
```

#### 4. Bygg en full DNF

```{.math-exercise}
#| label: discrete-logic-hand-dnf
#| field-labels: Antall ledd, Antall literaler
#| partial-credit: true
La $F=(p\lor q)\land(r\to p)$. Sett opp åtte rader og skriv full DNF. Hvor mange sanne rader får du? _[5] Hvor mange forekomster av literaler er det i full DNF med alle tre variablene i hvert ledd? _[15]
```

#### 5. Finn en motmodell

```{.math-exercise}
#| label: discrete-logic-hand-argument
#| field-labels: Verdi av p, Verdi av q, Verdi av r
#| partial-credit: true
Premissene er $p\to q$, $q\to r$ og $r$. Konklusjonen er $q$. Finn den eneste raden med sanne premisser og usann konklusjon. Oppgi $p$ _[0], $q$ _[0], $r$ _[1].
```

#### 6. Alltid eller aldri

```{.math-exercise}
#| label: discrete-logic-hand-tautology
#| field-labels: Sanne rader, Usanne rader
#| partial-credit: true
Lag tabellen for $((p\to q)\land\neg q)\to\neg p$. Hvor mange rader er sanne? _[4] Hvor mange er usanne? _[0] Navngi slutningsregelen og klassifiser også negasjonen av hele uttrykket.
```

#### 7. Fjern et ledd

```{.math-exercise}
#| label: discrete-logic-hand-reduction
#| field-labels: Før fjerning, Etter fjerning
#| partial-credit: true
La $F=(p\land q)\lor(p\land\neg q)\lor q$. På hvor mange av de fire radene er $F$ sann? _[3] Hvor mange sanne rader er det etter at første ledd fjernes? _[3] Begrunn med radene om funksjonen er bevart.
```

#### 8. Argument med tre premisser

```{.math-exercise}
#| label: discrete-logic-hand-chain
#| field-labels: Mulige rader, Moteksempler
#| partial-credit: true
Anta $p\lor q$, $p\to r$ og $q\to r$. Hvor mange av de åtte radene gjør alle premissene sanne? _[3] Hvor mange av dem gjør $r$ usann? _[0] Gi også et argument ved tilfeller.
```

#### 9. Når brytes løftet?

```{.math-exercise}
#| label: discrete-logic-promise
#| field-labels: Antall brudd
Vi lover $p\to q$. I en logg står parene $(p,q)$ i rekkefølgen $00,01,10,11,10$. Hvor mange rader bryter løftet? _[2]
```
