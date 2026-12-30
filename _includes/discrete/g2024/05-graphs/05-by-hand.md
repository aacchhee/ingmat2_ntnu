### Eksamenstrening på papir

Tegn søketreet og forklar hvorfor den første veien DFS finner, kan være lengre enn nødvendig.

Skriv utregningen på papir før du velger **Sjekk**. Feltene kontrollerer tallene. Vis også resonnementet, og la en medelev etterprøve det uten å se feltene.

#### 1. Grader og komplement

```{.math-exercise}
#| label: discrete-graphs-hand-edges
#| field-labels: Antall kanter, Kanter i komplementet
#| partial-credit: true
En enkel graf har grader $3,3,2,2,1,1$. Hvor mange kanter har grafen? _[6] Hvor mange har komplementet? _[9] Tegn et mulig par.
```

#### 2. Enveis forbindelser

```{.math-exercise}
#| label: discrete-graphs-hand-matrix
#| field-labels: Inngrad i B, Utgrad i B, Nåbare fra C
#| partial-credit: true
Pilene er $A\to B$, $B\to C$, $A\to C$ og $C\to B$. Skriv nabomatrisen i alfabetisk rekkefølge. Finn inngrad _[2] og utgrad _[1] i B. Hvor mange noder kan C nå medregnet seg selv? _[2]
```

#### 3. Skog

```{.math-exercise}
#| label: discrete-graphs-hand-tree
#| field-labels: Antall komponenter, Nye kanter
#| partial-credit: true
En urettet graf uten sykler har 11 noder og 8 kanter. Hvor mange komponenter har den? _[3] Hvor mange kanter må vi legge til for å få et tre? _[2] Begrunn med antall kanter i hver komponent.
```

#### 4. To grupper

```{.math-exercise}
#| label: discrete-graphs-hand-bipartite
#| field-labels: Antall kanter, Minste grad
#| partial-credit: true
I den komplette bipartitte grafen $K_{3,5}$ er hver node koblet til alle i den andre gruppen og ingen i sin egen. Hvor mange kanter er det? _[15] Hva er minste grad? _[3] Forklar hvorfor det ikke finnes trekanter.
```

#### 5. Samme grader

```{.math-exercise}
#| label: discrete-graphs-hand-isomorphic
#| field-labels: Komponenter i G, Komponenter i H
#| partial-credit: true
Graf $G$ har kantene AB, BC, CD, DE, EF, FA. Graf $H$ har AB, BC, CA, DE, EF, FD. Begge har nøyaktig nodene A til F. Hvor mange komponenter har $G$? _[1] Og $H$? _[2] Kan grafene være isomorfe? Begrunn.
```

#### 6. Kant eller node

```{.math-exercise}
#| label: discrete-graphs-hand-tour
#| field-labels: Odde grader, Lengde på Hamilton-sykel
#| partial-credit: true
Firkanten ABCD har sidene AB, BC, CD, DA og diagonalen BD. Hvor mange noder har odde grader? _[2] Finn en Euler-vandring og en Hamilton-sykel. Hvor mange kanter bruker Hamilton-sykelen? _[4]
```

#### 7. Køen

```{.math-exercise}
#| label: discrete-graphs-hand-bfs
#| field-labels: Avstand til F, Antall korteste veier
#| partial-credit: true
Bruk kantene AB, AC, BD, CD, CE, DF og EF i en urettet graf. Gjør BFS fra A med alfabetisk nabovalg. Tegn treet. Hva er avstanden til F? _[3] Hvor mange ulike korteste veier til F finnes i hele grafen? _[3]
```

#### 8. Stabelen

```{.math-exercise}
#| label: discrete-graphs-hand-dfs
#| field-labels: Plass til F, Dybde til E
#| partial-credit: true
Bruk kantene AB, AC, BD, CD, CE, DF og EF i en urettet graf. Gjør DFS fra A med alfabetisk nabovalg. Nummerer fra 1 ved første besøk. Hvilket nummer får F? _[6] Hvor mange kanter er det fra A til E i søketreet? _[4] Tegn treet og sammenlign med en korteste vei.
```

#### 9. Tell kantene

```{.math-exercise}
#| label: discrete-graphs-degree-sum
#| field-labels: Antall kanter
En urettet graf har grader $3,3,2,2,2,2$. Hvor mange kanter har grafen? _[7]
```
