### Eksamenstrening på papir

Tegn en prikk for hver node og en strek for hver kant. I en urettet graf kan du gå begge veier langs hver kant. Graden til en node er antall kantender der. Sjekk tegningen ved å legge sammen gradene. Hver kant skal være telt to ganger. I de to søkeoppgavene bruker du samme graf. Tegn gjerne en kopi til hvert søk, så du kan sammenligne trærne etterpå.

Velg **Sjekk** for å kontrollere tallene. Ta vare på tegningen og begrunnelsen for svarene dine.

#### 1. Grader og komplement

```{.math-exercise}
#| label: discrete-graphs-hand-edges
#| field-labels: Antall kanter, Kanter i komplementet
#| partial-credit: true
En enkel urettet graf har seks noder med grader $3,3,2,2,1,1$. Det går ingen kant fra en node til seg selv og høyst én kant mellom to noder. Hvor mange kanter har den? _[6] I komplementet tegner vi alle manglende kanter mellom ulike noder. Hvor mange kanter får vi der? _[9] Tegn et mulig par av grafer.
```

#### 2. Enveis forbindelser

```{.math-exercise}
#| label: discrete-graphs-hand-matrix
#| field-labels: Inngrad i B, Utgrad i B, Nåbare fra C
#| partial-credit: true
En graf med noder A, B og C har pilene $A\to B$, $B\to C$, $A\to C$ og $C\to B$. Skriv nabomatrisen med startnoder i radene og målnoder i kolonnene, begge i alfabetisk rekkefølge. Skriv 1 for en direkte pil og 0 ellers. Hvor mange piler går inn i B? _[2] Hvor mange går ut av B? _[1] Hvor mange noder kan du nå fra C når du også teller med C selv? _[2]
```

#### 3. Skog

```{.math-exercise}
#| label: discrete-graphs-hand-tree
#| field-labels: Antall komponenter, Nye kanter
#| partial-credit: true
En urettet graf har 11 noder, 8 kanter og ingen sykler. Hver sammenhengende del er et tre, altså en gruppe noder der det er akkurat én sti mellom hvert par. Hvor mange slike komponenter er det? _[3] Hvor mange kanter må du legge til for å binde dem sammen til ett tre? _[2] Begrunn med antall kanter i hver komponent.
```

#### 4. To grupper

```{.math-exercise}
#| label: discrete-graphs-hand-bipartite
#| field-labels: Antall kanter, Minste grad
#| partial-credit: true
Del åtte noder i to grupper med tre i den ene og fem i den andre. Koble hver node til alle i den andre gruppen og ingen i sin egen. Dette gir den komplette bipartitte grafen $K_{3,5}$. Hvor mange kanter er det? _[15] Hva er den minste graden? _[3] Hvorfor kan du ikke finne en trekant?
```

#### 5. Samme grader

```{.math-exercise}
#| label: discrete-graphs-hand-isomorphic
#| field-labels: Komponenter i G, Komponenter i H
#| partial-credit: true
To urettede grafer har nodene A til F. I $G$ har vi kantene AB, BC, CD, DE, EF og FA. I $H$ har vi AB, BC, CA, DE, EF og FD. Hvor mange sammenhengende komponenter har $G$? _[1] Hvor mange har $H$? _[2] Kan grafene være isomorfe, altså like etter at vi har byttet navn på nodene? Begrunn.
```

#### 6. Kant eller node

```{.math-exercise}
#| label: discrete-graphs-hand-tour
#| field-labels: Odde grader, Lengde på Hamilton-sykel
#| partial-credit: true
Tegn en firkant med sidene AB, BC, CD og DA og legg til diagonalen BD. Hvor mange noder har oddetallsgrad? _[2] Finn en Euler-vandring som bruker hver kant én gang og en Hamilton-sykel som besøker hver node én gang før den går tilbake til start. Hvor mange kanter bruker Hamilton-sykelen? _[4]
```

#### 7. Køen

```{.math-exercise}
#| label: discrete-graphs-hand-bfs
#| field-labels: Avstand til F, Antall korteste veier
#| partial-credit: true
En urettet graf har kantene AB, AC, BD, CD, CE, DF og EF. Gjør et bredde-først-søk (BFS) fra A. Bruk kø og legg nye naboer bakerst i alfabetisk rekkefølge. Hver gang du finner en ny node, tegner du kanten som førte deg dit. Hva er avstanden til F målt i kanter? _[3] Hvor mange ulike korteste veier fra A til F finner du hvis du ser på hele grafen? _[3]
```

#### 8. Stabelen

```{.math-exercise}
#| label: discrete-graphs-hand-dfs
#| field-labels: Plass til F, Dybde til E
#| partial-credit: true
En urettet graf har kantene AB, AC, BD, CD, CE, DF og EF. Gjør et dybde-først-søk (DFS) fra A. Gå til første uoppdagede nabo alfabetisk, og gå ett steg tilbake i søketreet når du står fast. Gi A nummer 1 og nummerer videre ved første besøk. Hvilket nummer får F? _[6] Hvor mange kanter er det fra A til E i søketreet? _[4] Tegn treet og sammenlign med en korteste vei i hele grafen.
```

#### 9. Tell kantene

```{.math-exercise}
#| label: discrete-graphs-degree-sum
#| field-labels: Antall kanter
I en urettet graf teller vi kantendene ved hver node og får gradene $3,3,2,2,2,2$. Hvor mange kanter har grafen? _[7]
```
