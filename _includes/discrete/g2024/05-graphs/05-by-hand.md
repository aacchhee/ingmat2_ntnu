### Eksamenstrening på papir

Tegn en prikk for hver node og en strek for hver kant. I en urettet graf kan du gå begge veier langs hver kant. Graden til en node er antall kantender der. Sjekk tegningen ved å legge sammen gradene. Hver kant skal være telt to ganger.

Tegn grafen før du svarer. I de to søkeoppgavene bruker du samme graf. Lag en kopi til hvert søk, så du kan sammenligne trærne etterpå.

#### 1. Grader og komplement

```{.math-exercise}
#| label: discrete-graphs-hand-edges
#| field-labels: Kanter i grafen, Kanter i komplementet
#| partial-credit: true
En enkel urettet graf har seks noder med gradene $3,3,2,2,1,1$. Enkel betyr at ingen node har en kant til seg selv, og at det er høyst én kant mellom to noder.

Antall kanter i grafen: _[6]

I komplementet tegner vi de kantene som mangler, og ingen andre.

Antall kanter i komplementet: _[9]
```

#### 2. Enveis forbindelser

```{.math-exercise}
#| label: discrete-graphs-hand-matrix
#| field-labels: Fra A til A, Fra A til B, Fra A til C, Fra B til A, Fra B til B, Fra B til C, Fra C til A, Fra C til B, Fra C til C
#| partial-credit: true
En graf har nodene $A$, $B$ og $C$ og pilene $A\to B$, $A\to C$, $B\to C$ og $C\to B$.

Skriv nabomatrisen. Raden viser hvor pilen starter, og kolonnen viser hvor den slutter. Bruk rekkefølgen $A$, $B$, $C$. Skriv 1 for en pil og 0 for ingen pil.

$M=$ mat[0,1,1; 0,0,1; 0,1,0]
```

Hvilken kolonne forteller hvor mange piler som går inn i $B$? Sjekk mot tegningen din. Hvilke noder kan du nå fra $C$?

#### 3. Skog

```{.math-exercise}
#| label: discrete-graphs-hand-tree
#| field-labels: Antall trær, Kanter vi må legge til
#| partial-credit: true
Et tre er en sammenhengende graf uten sykler. En graf som består av ett eller flere trær, kaller vi en skog.

En skog har 11 noder og 8 kanter.

Antall trær i skogen: _[3]
Kanter vi må legge til for å få ett tre: _[2]
```

Hvor mange kanter har et tre med $n$ noder? Bruk det til å begrunne svarene.

#### 4. To grupper

```{.math-exercise}
#| label: discrete-graphs-hand-bipartite
#| field-labels: Antall kanter, Grad i gruppen med tre, Grad i gruppen med fem
#| partial-credit: true
Grafen $K_{3,5}$ har tre noder i den ene gruppen og fem i den andre. Hver node er koblet til alle i den andre gruppen og ingen i sin egen.

Antall kanter: _[15]
Graden til hver node i gruppen med tre: _[5]
Graden til hver node i gruppen med fem: _[3]
```

Hvorfor kan grafen ikke ha en trekant?

#### 5. Samme grader

```{.math-exercise}
#| label: discrete-graphs-hand-isomorphic
#| field-labels: Graden til hver node, Komponenter i G, Komponenter i H
#| partial-credit: true
To urettede grafer har nodene A til F.

$G$ har kantene AB, BC, CD, DE, EF og FA.

$H$ har kantene AB, BC, CA, DE, EF og FD.

Alle noder i begge grafene har samme grad. Den er _[2]
Antall sammenhengende komponenter i $G$: _[1]
Antall sammenhengende komponenter i $H$: _[2]
```

To grafer er isomorfe når de blir like etter at vi har byttet navn på nodene. Kan $G$ og $H$ være isomorfe? Begrunn.

#### 6. Kant eller node

```{.math-exercise}
#| label: discrete-graphs-hand-tour
#| mode: set
#| vars: A, B, C, D
#| field-labels: Noder med oddetallsgrad, Tredje node, Fjerde node
#| partial-credit: true
Tegn en firkant med sidene AB, BC, CD og DA. Legg til diagonalen BD.

Hvilke noder har oddetallsgrad? Skriv store bokstaver med komma mellom. __[B, D]

En Hamilton-sykel besøker hver node én gang og går så tilbake til start. Fullfør den som begynner med kanten fra $A$ til $B$.

$A\to B\to$ _[C] $\to$ _[D] $\to A$
```

En Euler-vandring bruker hver kant nøyaktig én gang. Finn en i tegningen din. Hvor må den starte og slutte?

#### 7. Køen

En urettet graf har kantene AB, AC, BD, CD, CE, DF og EF. Gjør et bredde-først-søk (BFS) fra A. Bruk kø og legg nye naboer bakerst i alfabetisk rekkefølge.

Skriv avstanden fra A til hver node, målt i kanter. Skriv så hvor mange ulike korteste veier som går dit fra A. For A selv er svarene 0 og 1.

::: {.answer-table style="--columns: 7"}
```{.math-exercise}
#| label: discrete-graphs-hand-bfs
#| field-labels: Avstand node A, Avstand node B, Avstand node C, Avstand node D, Avstand node E, Avstand node F, Korteste veier node A, Korteste veier node B, Korteste veier node C, Korteste veier node D, Korteste veier node E, Korteste veier node F
#| partial-credit: true
**Node** $A$ $B$ $C$ $D$ $E$ $F$
**Avstand** _[0] _[1] _[1] _[2] _[2] _[3]
**Korteste veier** _[1] _[1] _[1] _[2] _[1] _[3]
```
:::

Tegn de korteste veiene til F på tegningen din.

#### 8. Stabelen

Bruk den samme grafen, med kantene AB, AC, BD, CD, CE, DF og EF. Gjør et dybde-først-søk (DFS) fra A. Gå alltid til den første uoppdagede naboen i alfabetet. Gå ett steg tilbake når du står fast.

Nummerer nodene i den rekkefølgen du oppdager dem. Skriv så hvor mange kanter det er fra A til hver node i søketreet.

::: {.answer-table style="--columns: 7"}
```{.math-exercise}
#| label: discrete-graphs-hand-dfs
#| field-labels: Nummer node A, Nummer node B, Nummer node C, Nummer node D, Nummer node E, Nummer node F, Kanter fra A node A, Kanter fra A node B, Kanter fra A node C, Kanter fra A node D, Kanter fra A node E, Kanter fra A node F
#| partial-credit: true
**Node** $A$ $B$ $C$ $D$ $E$ $F$
**Nummer** _[1] _[2] _[4] _[3] _[5] _[6]
**Kanter fra A** _[0] _[1] _[3] _[2] _[4] _[5]
```
:::

Sammenlign med tabellen i oppgave 7. Hvilket søk gir de korteste veiene?

#### 9. Tell kantene

```{.math-exercise}
#| label: discrete-graphs-degree-sum
#| field-labels: Antall kanter
Nodene i en urettet graf har gradene $3,3,2,2,2,2$.

Antall kanter i grafen: _[7]
```
