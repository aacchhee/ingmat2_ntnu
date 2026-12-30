### Eksamenstrening på papir

Tegn én kolonne for hvert uttrykk du regner ut. Skriv 1 for sant og 0 for usant. I et par som 01 er det første utsagnet usant og det andre sant. Les $\lor$ som «eller» (minst én), $\land$ som «og» og $\neg$ som «ikke». En pil $p\to q$ betyr «hvis $p$, så $q$». Løftet brytes bare når $p$ er sann og $q$ er usann.

Velg **Sjekk** når du er klar. Feltene kontrollerer tallene. Prøv også å forklare hvorfor du fikk dem. Når du vurderer et argument, kan du stryke alle radene der minst ett av premissene er usant. Sjekk konklusjonen på radene du har igjen.

#### 1. Fyll ut kolonnen

```{.math-exercise}
#| label: discrete-logic-hand-truth
#| field-labels: Rad 00, Rad 01, Rad 10, Rad 11
#| partial-credit: true
Lag først kolonner for $p\lor q$ og $\neg p$. Finn så sannhetsverdien til $(p\lor q)\to\neg p$. Skriv 0 eller 1 for hver rad i rekkefølgen $(p,q)=00,01,10,11$. _[1] _[1] _[0] _[0]
```

#### 2. Nødvendig eller tilstrekkelig

```{.math-exercise}
#| label: discrete-logic-hand-necessary
#| field-labels: Brudd på første krav, Brudd på andre krav
#| partial-credit: true
I en logg finner du fem observasjoner av $(p,q)$, nemlig $00,01,01,10,11$. Tell med begge forekomstene av 01. Hvor mange observasjoner bryter kravet «$p$ er tilstrekkelig for $q$»? _[1] Hvor mange bryter «$p$ er nødvendig for $q$»? _[2] Skriv også de to kravene med piler på papiret.
```

#### 3. De Morgans lover

```{.math-exercise}
#| label: discrete-logic-hand-laws
#| field-labels: Første antall, Andre antall
#| partial-credit: true
Lag alle fire rader for $(p,q)$. På hvor mange rader er $\neg(p\land q)$ sann? _[3] På hvor mange er $\neg p\land\neg q$ sann? _[1] Skriv om den første formelen slik at «ikke» bare står foran enkeltvariabler. Behold samme sannhetsverdi på alle radene.
```

#### 4. Bygg en full DNF

```{.math-exercise}
#| label: discrete-logic-hand-dnf
#| field-labels: Antall ledd, Antall literaler
#| partial-credit: true
La $F=(p\lor q)\land(r\to p)$. Lag en rad for hvert element i det kartesiske produktet $\{0,1\}^3$, altså alle åtte kombinasjonene av $p,q,r$. Hvor mange rader gjør $F$ sann? _[5] Skriv full DNF med ett «og»-ledd per sann rad. Alle tre variablene må være med i hvert ledd. Hvor mange ganger forekommer det en variabel med eller uten «ikke» foran, altså en literal? _[15]
```

#### 5. Finn et moteksempel

```{.math-exercise}
#| label: discrete-logic-hand-argument
#| field-labels: Verdi av p, Verdi av q, Verdi av r
#| partial-credit: true
Noen hevder at $q$ følger av premissene $p\to q$, $q\to r$ og $r$. Finn et moteksempel der alle tre premissene er sanne og konklusjonen er usann. Oppgi verdiene av $p$ _[0], $q$ _[0] og $r$ _[1].
```

#### 6. Alltid eller aldri

```{.math-exercise}
#| label: discrete-logic-hand-tautology
#| field-labels: Sanne rader, Usanne rader
#| partial-credit: true
Lag en sannhetstabell for $((p\to q)\land\neg q)\to\neg p$. Hvor mange rader gir 1 i siste kolonne? _[4] Hvor mange gir 0? _[0] Hvilken slutningsregel kjenner du igjen? Hva kaller vi en formel med de verdiene du får hvis du negerer hele siste kolonne?
```

#### 7. Fjern et ledd

```{.math-exercise}
#| label: discrete-logic-hand-reduction
#| field-labels: Før fjerning, Etter fjerning
#| partial-credit: true
La $F=(p\land q)\lor(p\land\neg q)\lor q$. På hvor mange av de fire radene er $F$ sann? _[3] Fjern leddet $p\land q$. Hvor mange sanne rader får du nå? _[3] Sammenlign også hvilke rader det er. Hvorfor er det viktig å sjekke mer enn antallet?
```

#### 8. Argument med tre premisser

```{.math-exercise}
#| label: discrete-logic-hand-chain
#| field-labels: Mulige rader, Moteksempler
#| partial-credit: true
Premissene er $p\lor q$, $p\to r$ og $q\to r$. Hvor mange av de åtte radene gjør alle tre sanne? _[3] Hvor mange av disse radene gjør konklusjonen $r$ usann? _[0] Prøv så å begrunne svaret med ord ved å ta for deg tilfellet der $p$ er sann og tilfellet der $q$ er sann.
```

#### 9. Når brytes løftet?

```{.math-exercise}
#| label: discrete-logic-promise
#| field-labels: Antall brudd
En sensor skal tenne en lampe ($q$) hvis den oppdager bevegelse ($p$). Løftet er altså $p\to q$. Vi finner følgende par $(p,q)$ i loggen i tur og orden, $00,01,10,11,10$. Hvor mange ganger ble løftet brutt? _[2]
```
