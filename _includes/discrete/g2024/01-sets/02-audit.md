### Hvilke plater kan vi sende videre?

Vi har åtte metallplater, nummerert fra 1 til 8. Vi bruker de opprinnelige resultatene fra de to prøvene. Platene i $A=\{1,2,3,4\}$ har riktig størrelse, og platene i $B=\{3,4,5,6\}$ tåler belastningen. For å gå videre til neste prøve holder det å ha bestått minst én av disse to. Hvor mange plater skal vi hente?

Alle platene vi kan velge blant, utgjør **universet** $U=\{1,2,3,4,5,6,7,8\}$. Nummer 3 er med i $A$, som vi skriver $3\in A$. Nummer 5 er ikke med, altså $5\notin A$.

**Unionen** $A\cup B$ samler alle som er med i minst én mengde. **Snittet** $A\cap B$ inneholder dem som er med i begge. Strekene i $|A|$ betyr antall elementer i $A$. Et annet navn på dette antallet er **kardinaliteten**.

Når vi teller opp fire plater i hver mengde, teller vi både 3 og 4 dobbelt. Trekk fra én gang for hver av dem.

$$
|A\cup B|=|A|+|B|-|A\cap B|=4+4-2=6.
$$

Velg **Union** i [diagrammet](#sets). Hvilke seks plater skal vi hente?

::: {.reading-step #wave-trials title="Gå i dybden · Hvor mange forsøk kan vi bruke?"}
I et [forsøk med en streng](pde-06-string.qmd) vil vi finne bølgefarten på to måter. I noen opptak kan vi følge en puls og måle hvor langt den går på en viss tid. I andre kan vi måle avstanden mellom knutene i en stående bølge og bruke den kjente frekvensen. Vi vil sammenligne de to anslagene fra samme forsøk.

Nå bruker vi forsøksnumre i stedet for platenumre. Pulsen er tydelig i $P=\{11,12,14\}$. Vi kan stole på avstanden mellom knutene i $K=\{12,13\}$. Følg hvert nummer fra venstre mot høyre.

| Forsøk | Puls | Knuter | Begge mål |
|:--|:--|:--|:--|
| 11 | ja | nei | nei |
| 12 | ja | ja | ja |
| 13 | nei | ja | nei |
| 14 | ja | nei | nei |

Bare 12 er med i snittet. Vi kan bruke minst én metode i $3+2-1=4$ forsøk. Vil du skrive svarene kort, kan du bruke ett siffer for puls og ett for knuter, med `1` for ja og `0` for nei. Da får forsøk 11 koden `10` og forsøk 12 koden `11`.

Om vi også får målt knutene i forsøk 14, går koden der fra `10` til `11`. Nå kan vi sammenligne metodene i to forsøk. Antallet forsøk med minst ett mål er fortsatt $3+3-2=4$.
:::

### Tre måter å ta bort plater på

Vi er tilbake ved metallplatene. Tenk deg at du har hentet alle som har riktig størrelse, og skal legge tilbake dem som også tålte belastningen. Da sitter du igjen med $A\setminus B=\{1,2\}$. Bytter du om på rekkefølgen, får du $B\setminus A=\{5,6\}$. Vi kaller dette **differansen** mellom to mengder.

Alle platene som mangler i $A$, utgjør **komplementet** $A^c=U\setminus A$. Her får vi $\{5,6,7,8\}$. Legg merke til at både 7 og 8 er med. De er utenfor begge sirklene.

For å finne dem som besto nøyaktig én prøve, samler vi de to differansene $\{1,2\}$ og $\{5,6\}$. Dette kalles **symmetrisk differanse** og skrives $A\triangle B$. Tabellen viser hvordan vi kan finne de samme platene i Python.

| Hva vil vi finne? | Mengde | Python |
|:--|:--|:--|
| Minst én prøve | $A\cup B$ | `A.union(B)` |
| Begge prøver | $A\cap B$ | `A & B` |
| Bare riktig størrelse | $A\setminus B$ | `A - B` |
| Alle utenfor $A$ | $A^c=U\setminus A$ | `U - A` |
| Nøyaktig én prøve | $A\triangle B$ | `A ^ B` |

En **delmengde** av $A$ er en mengde der hvert element er med i $A$. Vi skriver for eksempel $\{1,2\}\subseteq A$. Legg merke til forskjellen på tallet $3\in A$ og mengden $\{3\}\subseteq A$. Den tomme mengden $\varnothing$ har ingen elementer. Derfor finnes det heller ingen elementer i den som mangler i $A$. Den er altså en delmengde av $A$, og det samme gjelder uansett hvilken mengde vi velger.

::: {.reading-step title="Gå i dybden · To måter å finne dem som besto én prøve"}
Vi vil vise at $A\triangle B=(A\cup B)\setminus(A\cap B)$ for alle mengder $A$ og $B$. To mengder er like når de inneholder akkurat de samme elementene. Vi sjekker derfor begge retninger.

Velg et element fra venstre side. Det er i nøyaktig én av mengdene. Da er det i unionen, men utenfor snittet. Altså er det med på høyre side.

Velg nå et element fra høyre side. Det er i unionen, så det er med minst ett sted. Det er utenfor snittet, så det kan ikke være med begge steder. Da må det være med nøyaktig ett sted, som er kravet på venstre side.

Den første retningen alene kunne ha latt høyre side inneholde flere elementer. Den andre utelukker det.
:::

### Hva om platen har en sprekk?

Ved en siste kontroll finner vi sprekker i platene $C=\{2,4,7\}$. Ingen av disse skal videre, uansett hvor bra det gikk på prøvene. Tegn en tredje sirkel for $C$. Hvilken plate ligger nå i alle tre sirklene?

Først vil vi samle alle som besto minst én prøve, og så ta bort alle med sprekk. Vi kaller mengden som oppfyller dette **kravet**, $K$. I programmet står parentesen et annet sted. La $F$ være mengden av plater som programmet **faktisk** sender videre.

$$
K=(A\cup B)\setminus C,\qquad F=A\cup(B\setminus C).
$$

Følg plate 2. I $K$ finner vi den først i unionen og tar den så bort på grunn av sprekken. I $F$ tar vi bare bort skadde plater fra $B$. Plate 2 kommer likevel med via $A$. Går det slik med alle tre skadde plater?

Lag to lister før du kjører. I $F\setminus K$ finner du plater som feilaktig slipper gjennom. I $K\setminus F$ finner du dem som feilaktig blir stoppet. I koden betyr `|` union.

```{.pyodide-python}
#| label: discrete-sets-compare
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
C = {2, 4, 7}
krav = (A | B) - C
faktisk = A | (B - C)
print("Slapp gjennom", sorted(faktisk - krav))
print("Stoppet", sorted(krav - faktisk))
print("Alle avvik", sorted(faktisk ^ krav))
```

Flytt parentesene på linjen med `faktisk`. Hvorfor skal alle tre utskriftene nå vise tomme lister? Sett `faktisk` tilbake til den opprinnelige linjen og legg 6 til i `C`. Gir denne nye skaden et nytt avvik? Forklar hvilken rolle $A$ spiller.

::: {.reading-step title="Gå i dybden · Like mange kan skjule en feil"}
Med $C=\{2,4,7\}$ er den riktige leveransen $\{1,3,5,6\}$. Du får en eske med $\{1,2,5,6\}$. Det er fire plater i esken, akkurat som bestilt. Men når du sammenligner numrene, ser du at 2 er med i stedet for 3. Den symmetriske differansen er $\{2,3\}$.

Slik går det alltid når to ulike, endelige mengder er like store. Hvis det finnes et ekstra element i den ene, må det også mangle minst ett element der for at antallene skal bli like. Derfor har den symmetriske differansen minst to elementer.
:::
