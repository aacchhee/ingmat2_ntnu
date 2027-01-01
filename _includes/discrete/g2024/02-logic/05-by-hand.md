### Eksamenstrening på papir

Skriv 1 for sant og 0 for usant. Les $\lor$ som «eller» (minst én), $\land$ som «og» og $\neg$ som «ikke». Pilen $p\to q$ betyr «hvis $p$, så $q$». Den er usann bare når $p$ er sann og $q$ er usann.

Fyll ut tabellene fra venstre mot høyre. Da har du alltid kolonnene du trenger til den neste. Velg **Sjekk** når du er ferdig. En rute blir rød hvis verdien er feil.

#### 1. Fyll ut sannhetstabellen

Hva blir $(p\lor q)\to\neg p$ på hver rad?

::: {.answer-table style="--columns: 5"}
```{.math-exercise}
#| label: discrete-logic-hand-truth
#| field-labels: Rad 00 p∨q, Rad 00 ¬p, Rad 00 hele formelen, Rad 01 p∨q, Rad 01 ¬p, Rad 01 hele formelen, Rad 10 p∨q, Rad 10 ¬p, Rad 10 hele formelen, Rad 11 p∨q, Rad 11 ¬p, Rad 11 hele formelen
#| partial-credit: true
$p$ $q$ $p\lor q$ $\neg p$ $(p\lor q)\to\neg p$
$0$ $0$ _[0] _[1] _[1]
$0$ $1$ _[1] _[1] _[1]
$1$ $0$ _[1] _[0] _[0]
$1$ $1$ _[1] _[0] _[0]
```
:::

#### 2. Nødvendig eller tilstrekkelig

En logg har fem observasjoner av $p$ og $q$. Vi sammenligner dem med to krav.

- **Krav 1:** $p$ er tilstrekkelig for $q$.
- **Krav 2:** $p$ er nødvendig for $q$.

Skriv begge kravene med piler på papir. Skriv så 1 i tabellen når observasjonen oppfyller kravet, og 0 når den bryter det.

::: {.answer-table style="--columns: 4"}
```{.math-exercise}
#| label: discrete-logic-hand-necessary
#| field-labels: Observasjon 1 krav 1, Observasjon 1 krav 2, Observasjon 2 krav 1, Observasjon 2 krav 2, Observasjon 3 krav 1, Observasjon 3 krav 2, Observasjon 4 krav 1, Observasjon 4 krav 2, Observasjon 5 krav 1, Observasjon 5 krav 2
#| partial-credit: true
$p$ $q$ **Krav 1** **Krav 2**
$0$ $0$ _[1] _[1]
$0$ $1$ _[1] _[0]
$0$ $1$ _[1] _[0]
$1$ $0$ _[0] _[1]
$1$ $1$ _[1] _[1]
```
:::

#### 3. De Morgans lover

Har $\neg(p\land q)$ og $\neg p\land\neg q$ samme sannhetsverdi på alle rader?

::: {.answer-table style="--columns: 4"}
```{.math-exercise}
#| label: discrete-logic-hand-laws
#| field-labels: Rad 00 ¬(p∧q), Rad 00 ¬p∧¬q, Rad 01 ¬(p∧q), Rad 01 ¬p∧¬q, Rad 10 ¬(p∧q), Rad 10 ¬p∧¬q, Rad 11 ¬(p∧q), Rad 11 ¬p∧¬q
#| partial-credit: true
$p$ $q$ $\neg(p\land q)$ $\neg p\land\neg q$
$0$ $0$ _[1] _[1]
$0$ $1$ _[1] _[0]
$1$ $0$ _[1] _[0]
$1$ $1$ _[0] _[0]
```
:::

Skriv $\neg(p\land q)$ på nytt slik at «ikke» bare står foran $p$ og $q$ hver for seg. Kontroller med en ny kolonne på papir.

#### 4. Bygg en full DNF

La $F=(p\lor q)\land(r\to p)$. På hvilke rader er $F$ sann? Lag gjerne egne kolonner for $p\lor q$ og $r\to p$ på papir.

::: {.answer-table style="--columns: 4"}
```{.math-exercise}
#| label: discrete-logic-hand-dnf
#| field-labels: Rad 000 F, Rad 001 F, Rad 010 F, Rad 011 F, Rad 100 F, Rad 101 F, Rad 110 F, Rad 111 F
#| partial-credit: true
$p$ $q$ $r$ $F$
$0$ $0$ $0$ _[0]
$0$ $0$ $1$ _[0]
$0$ $1$ $0$ _[1]
$0$ $1$ $1$ _[0]
$1$ $0$ $0$ _[1]
$1$ $0$ $1$ _[1]
$1$ $1$ $0$ _[1]
$1$ $1$ $1$ _[1]
```
:::

Skriv så full DNF på papir. Ta ett «og»-ledd for hver rad der du skrev 1. Både $p$, $q$ og $r$ skal være med i hvert ledd, med eller uten $\neg$. Raden 010 gir for eksempel leddet $\neg p\land q\land\neg r$.

#### 5. Finn et moteksempel

```{.math-exercise}
#| label: discrete-logic-hand-argument
#| field-labels: Verdi av p, Verdi av q, Verdi av r
#| partial-credit: true
Noen hevder at $q$ følger av disse tre premissene.

$p\to q,\qquad q\to r,\qquad r$

Finn et moteksempel. Alle premissene skal være sanne, og $q$ skal være usann.

$p=$ _[0]
$q=$ _[0]
$r=$ _[1]
```

#### 6. Alltid eller aldri

La $F=((p\to q)\land\neg q)\to\neg p$.

::: {.answer-table style="--columns: 6"}
```{.math-exercise}
#| label: discrete-logic-hand-tautology
#| field-labels: Rad 00 p→q, Rad 00 ¬q, Rad 00 (p→q)∧¬q, Rad 00 F, Rad 01 p→q, Rad 01 ¬q, Rad 01 (p→q)∧¬q, Rad 01 F, Rad 10 p→q, Rad 10 ¬q, Rad 10 (p→q)∧¬q, Rad 10 F, Rad 11 p→q, Rad 11 ¬q, Rad 11 (p→q)∧¬q, Rad 11 F
#| partial-credit: true
$p$ $q$ $p\to q$ $\neg q$ $(p\to q)\land\neg q$ $F$
$0$ $0$ _[1] _[1] _[1] _[1]
$0$ $1$ _[1] _[0] _[0] _[1]
$1$ $0$ _[0] _[1] _[0] _[1]
$1$ $1$ _[1] _[0] _[0] _[1]
```
:::

Hva kaller vi en formel med en slik siste kolonne? Hva kaller vi $\neg F$? Hvilken slutningsregel kjenner du igjen?

#### 7. Fjern et ledd

La $F=(p\land q)\lor(p\land\neg q)\lor q$. Vi fjerner det første leddet og får $G=(p\land\neg q)\lor q$.

::: {.answer-table style="--columns: 4"}
```{.math-exercise}
#| label: discrete-logic-hand-reduction
#| field-labels: Rad 00 F, Rad 00 G, Rad 01 F, Rad 01 G, Rad 10 F, Rad 10 G, Rad 11 F, Rad 11 G
#| partial-credit: true
$p$ $q$ $F$ $G$
$0$ $0$ _[0] _[0]
$0$ $1$ _[1] _[1]
$1$ $0$ _[1] _[1]
$1$ $1$ _[1] _[1]
```
:::

Kan vi fjerne leddet uten å endre formelen? Hvorfor holder det ikke at $F$ og $G$ har like mange 1-ere?

#### 8. Argument med tre premisser

Premissene er $p\lor q$, $p\to r$ og $q\to r$. Skriv 1 på radene der alle tre er sanne, og 0 på de andre.

::: {.answer-table style="--columns: 4"}
```{.math-exercise}
#| label: discrete-logic-hand-chain
#| field-labels: Rad 000 alle tre sanne, Rad 001 alle tre sanne, Rad 010 alle tre sanne, Rad 011 alle tre sanne, Rad 100 alle tre sanne, Rad 101 alle tre sanne, Rad 110 alle tre sanne, Rad 111 alle tre sanne
#| partial-credit: true
$p$ $q$ $r$ **Alle tre sanne**
$0$ $0$ $0$ _[0]
$0$ $0$ $1$ _[0]
$0$ $1$ $0$ _[0]
$0$ $1$ $1$ _[1]
$1$ $0$ $0$ _[0]
$1$ $0$ $1$ _[1]
$1$ $1$ $0$ _[0]
$1$ $1$ $1$ _[1]
```
:::

Hva er $r$ på radene der du skrev 1? Kan vi da slutte $r$ fra de tre premissene? Begrunn også med ord. Ta først tilfellet der $p$ er sann, og så tilfellet der $q$ er sann.

#### 9. Når brytes løftet?

```{.math-exercise}
#| label: discrete-logic-promise
#| mode: set
#| field-labels: Tidspunkter med brudd
#| partial-credit: true
En sensor skal tenne en lampe når den oppdager bevegelse. La $p$ bety «det er bevegelse» og $q$ bety «lampen lyser». Løftet er $p\to q$.

Loggen viser $(p,q)$ ved fem tidspunkter.

$1:\ (0,0)\qquad 2:\ (0,1)\qquad 3:\ (1,0)\qquad 4:\ (1,1)\qquad 5:\ (1,0)$

Ved hvilke tidspunkter ble løftet brutt? Skriv numrene med komma mellom. __[3, 5]
```
