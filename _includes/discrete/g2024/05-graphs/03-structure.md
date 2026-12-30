### Fra tegning til naboliste

En **graf** $G=(V,E)$ har en mengde noder $V$ og en mengde kanter $E$. I [brytereksemplet](#model) er hver innstilling en node. Bokstaven E i tabellen er navnet på én av nodene. To noder er **naboer** når en kant forbinder dem. Fra A kan vi slå om siste bit og få B. Hva får vi ved å slå om første eller midterste bit?

Tegn én kant per lovlig overgang. Begge retninger virker, så vi bruker en **urettet** kant $\{A,B\}$. Hvis vi bare kunne slå på brytere, måtte vi brukt **rettede** kanter som $(A,B)$. Da kan vi nå B fra A uten å kunne nå A fra B.

### Tre måter å lagre samme graf på

En kantliste tar med hvert par én gang i en enkel, urettet graf. En **naboliste** gir alle naboene til hver node. En **nabomatrise** har 1 i rad $i$, kolonne $j$ når vi kan gå direkte fra $i$ til $j$, ellers 0. Med alfabetisk rekkefølge gir A raden $(0,1,0,0,0,1)$. Skriv B-raden. Hvorfor blir matrisen symmetrisk?

**Graden** er antallet kantender ved en node. Hver urettet kant bidrar med to til gradsummen, så $\sum_{v\in V}\deg(v)=2|E|$. I en rettet graf teller vi inngrad og utgrad hver for seg. Hver av summene er da antallet piler.

### Hvilken struktur ser vi?

En enkel graf har ingen løkker eller parallelle kanter. En løkke går fra en node til seg selv og bidrar med to i urettet grad. I en multigraf kan flere kanter forbinde samme par. I en tom graf er det ingen kanter. I den komplette enkle grafen $K_n$ er alle ulike noder naboer. Den har $n(n-1)/2$ kanter fordi hvert par telles to ganger i $n(n-1)$.

En urettet graf er **sammenhengende** hvis det finnes en sti mellom hvert par. Velg én node. Alle nodene vi kan nå derfra, med kantene mellom dem, utgjør en komponent. I en rettet graf må vi følge pilene. Hvis alle kan nå alle, er grafen sterkt sammenhengende.

Et **tre** er en sammenhengende urettet graf uten sykler. Det er nøyaktig én sti mellom hvert par. To ulike stier ville ha gitt en sykel. Et **spenntre** bruker alle nodene og et utvalg av kantene. I en sammenhengende graf gir begge søkene et spenntre med $n-1$ kanter, én for hver node etter roten. I en usammenhengende graf må vi starte på nytt i hver gjenværende komponent. Da får vi en skog.

En **bipartitt** graf kan deles i to nodegrupper slik at hver kant går mellom gruppene. Del bryterkodene etter partall eller oddetall enere. Hvorfor skifter vi gruppe i hvert steg? En odde sykel gjør en slik deling umulig fordi vi da måtte ha skiftet gruppe et odde antall ganger og endt i samme gruppe.

### Omtegning og komplement

En **isomorfi** er en en-til-en-kobling av alle nodene som bevarer naboskap begge veier. Kantene AB, BC, CD og DA danner samme graf som 13, 32, 24 og 41. Følg syklene i rekkefølge for å finne koblingen. Ulike gradslister avkrefter isomorfi. Like grader er utilstrekkelig. Sammenlign en sekskant med to separate trekanter.

**Komplementet** til en enkel urettet graf har de samme nodene og akkurat de manglende kantene mellom ulike noder. I firkanten ovenfor er det AC og BD. Hva blir graden i komplementet hvis graden var $k$ blant $n$ noder?

### Skal vi besøke hver kant eller hver node?

En **Euler-vandring** bruker hver kant nøyaktig én gang. I en sammenhengende urettet graf finnes en lukket slik vandring når alle grader er partall. Med nøyaktig to odde grader får vi en åpen vandring mellom disse to nodene. Ellers er det umulig. Hver passering underveis parer én inngang med én utgang.

En **Hamilton-sti** besøker hver node nøyaktig én gang. En Hamilton-sykel lukker runden med en kant tilbake til start. I sekskanten finnes både en Euler-runde og en Hamilton-sykel. Legg til AC. Vi beholder Hamilton-sykelen, men A og C får odde grader. Hvilken Euler-vandring kan vi fortsatt finne?

::: {.reading-step title="Gå i dybden · To trekanter som deler én node"}
Tegn trekantene ABC og ADE. Finn en lukket Euler-vandring. Vis at ingen Hamilton-sykel finnes ved å undersøke hva som skjer når A tas bort. Forklar hvorfor en node med høy grad kan være viktig for sammenhengen, og lag et eksempel der en node med lavere grad er viktigere.
:::
