### Fra tre brytere til seks noder

Et testpanel har tre brytere. I hvert steg slår vi om nøyaktig én. Innstillingene 010 og 101 er forbudt. Vi starter i 000 og vil til 110. Bruk tuplene fra [kapittel 1](discrete-01-sets.qmd#bits). Skriv alle åtte, stryk de to forbudte og gi resten navn.

| Navn | A | B | C | D | E | F |
|:--|:--|:--|:--|:--|:--|:--|
| Kode | 000 | 001 | 011 | 111 | 110 | 100 |

En **graf** $G=(V,E)$ har en mengde noder $V$ og en mengde kanter $E$. Her er hver innstilling en node. Bokstaven E i tabellen er navnet på én av nodene. To noder er **naboer** når en kant forbinder dem. Fra A kan vi slå om siste bit og få B. Hva får vi ved å slå om første eller midterste bit?

Tegn én kant per lovlig overgang. Begge retninger virker, så vi bruker en **urettet** kant $\{A,B\}$. Hvis vi bare kunne slå på brytere, måtte vi brukt **rettede** kanter som $(A,B)$. Da kan vi nå B fra A uten å kunne nå A fra B.

### Tre måter å lagre samme graf på

En kantliste tar med hvert par én gang i en enkel, urettet graf. En **naboliste** gir alle naboene til hver node. En **nabomatrise** har 1 i rad $i$, kolonne $j$ når vi kan gå direkte fra $i$ til $j$, ellers 0. Med alfabetisk rekkefølge gir A raden $(0,1,0,0,0,1)$. Skriv B-raden. Hvorfor blir matrisen symmetrisk?

Kontroller tegningen med koden. `zip` legger to koder over hverandre. `sum` teller sanne sammenligninger. Hvor mange ganger blir hver kant skrevet ut? Fjern F fra ordboken og se hvilke lister som endres.

```{.pyodide-python}
#| label: discrete-graphs-neighbors
koder = {"A": "000", "B": "001", "C": "011",
         "D": "111", "E": "110", "F": "100"}

for u in koder:
    naboer = []
    for v in koder:
        ulike = sum(x != y for x, y in zip(koder[u], koder[v]))
        if ulike == 1:
            naboer.append(v)
    print(u, naboer)
```

**Graden** er antallet kantender ved en node. Hver urettet kant bidrar med to til gradsummen, så $\sum_{v\in V}\deg(v)=2|E|$. I en rettet graf teller vi inngrad og utgrad hver for seg. Hver av summene er da antallet piler.

```{.math-exercise}
#| label: discrete-graphs-degree-sum
#| field-labels: Antall kanter
En urettet graf har grader $3,3,2,2,2,2$. Hvor mange kanter har grafen? _[7]
```
