### Hva kan vi lese ut av en tegning?

Tegn seks rom med en dør mellom hvert av parene AB, BC, CD, DE, EF og FA. Du kan gå begge veier gjennom hver dør. Vi får en graf der rommene er **noder** og dørene er **kanter**. Rom som deler en dør, er **naboer**. Fra A kan vi gå rett til B eller F. Kjenner du igjen [kartet over bryterne](#model)?

Vi skriver grafen som $G=(V,E)$, der $V$ er mengden av noder og $E$ er mengden av kanter. Bokstaven E er også navnet på ett av rommene. I formelen betyr $|E|$ antall kanter i hele grafen, altså hvor mange dører vi har.

Døren mellom A og B gir en **urettet** kant $\{A,B\}$. Hvis vi bare kan gå fra A til B, tegner vi en pil og skriver en **rettet** kant $(A,B)$. Da betyr rekkefølgen noe.

::: {.reading-step title="Gå i dybden · Tre måter å lagre kartet på"}
I en **kantliste** skriver vi hver dør én gang. Her får vi AB, BC, CD, DE, EF og FA.

I en **naboliste** skriver vi alle naboene til hvert rom. For A skriver vi B og F. For B skriver vi A og C. Fortsett rundt sekskanten. Nå finner du hver dør to steder, én gang for hvert av rommene den forbinder.

I en **nabomatrise** har vi en rad og en kolonne for hvert rom. Skriv `1` hvis du kan gå direkte fra rommet i raden til rommet i kolonnen, ellers `0`. Med alfabetisk rekkefølge begynner vi slik.

| Fra | A | B | C | D | E | F |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|
| A | `0` | `1` | `0` | `0` | `0` | `1` |
| B | `1` | `0` | `1` | `0` | `0` | `0` |

En dør mellom A og B gir `1` både i rad A, kolonne B og i rad B, kolonne A. Slik er det for alle dørene. Derfor er hele matrisen symmetrisk om diagonalen. Med enveiskjøring kan denne symmetrien forsvinne.
:::

### Hvor mange dører har vi telt?

**Graden** til en node er antall kantender ved noden. I sekskanten har hvert rom to dører. Går vi fra rom til rom og teller, får vi $6\cdot 2=12$. Men hver dør er med i opptellingen fra begge sider. Vi har altså seks dører.

Dette kalles **håndtrykkslemmaet**. Hver urettet kant bidrar med to til summen av gradene. Velg en node $v$ og skriv graden som $\deg(v)$. Tegnet $\sum_{v\in V}$ ber oss legge sammen bidragene fra alle nodene. Da får vi

$$
\sum_{v\in V}\deg(v)=2|E|.
$$

Med piler teller vi i stedet hvor mange som kommer inn (**inngrad**) og hvor mange som går ut (**utgrad**). Hver pil har én start og én slutt, så summen av inngradene og summen av utgradene er begge lik antall piler.

::: {.reading-step title="Gå i dybden · Om alle rom fikk dør til alle andre"}
En **enkel graf** har ingen kanter fra en node til seg selv og høyst én kant mellom to noder. En kant tilbake til samme node kalles en **løkke**. Den har to ender ved samme node og bidrar med to i urettet grad. Hvis to rom deler flere dører, kan vi tegne parallelle kanter i en **multigraf**.

Fjerner vi alle dørene, har vi en graf uten kanter, ofte kalt en tom graf. Går vi til den andre ytterligheten og forbinder alle par av ulike rom, får vi den **komplette grafen** $K_n$ på $n$ noder. Hver node har grad $n-1$, så antallet kanter er $n(n-1)/2$. For seks rom gir det $6\cdot5/2=15$ dører.

**Komplementet** til en enkel urettet graf har de samme nodene og akkurat de kantene som mangler mellom ulike noder. I sekskanten har A allerede dør til B og F. I komplementet har A derfor dør til C, D og E. En node med grad $k$ får grad $n-1-k$ i komplementet.
:::

### Kommer vi fram til alle rom?

En **sti** går langs kantene uten å gjenta noen node. En urettet graf er **sammenhengende** hvis det finnes en sti mellom hvert par av noder. Alle rom du kan nå fra A, med dørene mellom dem, utgjør én **komponent**. Hvis du stenger AB og DE i sekskanten, havner A, F og E i én komponent og B, C og D i en annen.

Med rettede kanter må du følge pilene. Hvis alle kan nå alle i pilenes retning, sier vi at grafen er **sterkt sammenhengende**.

Gå tilbake til dørene som kan brukes begge veier. Åpne AB igjen, men la DE være stengt. Alle rom henger sammen, og det er umulig å gå en runde tilbake til start uten å bruke en dør to ganger. En runde som bare gjentar startnoden og ikke bruker noen kant to ganger, kaller vi en **sykel**. En sammenhengende, urettet graf uten sykler kalles et **tre**. Det finnes akkurat én sti mellom hvert par av noder. To ulike stier ville gitt en runde der de skiller lag og møtes igjen.

::: {.reading-step title="Gå i dybden · Hvor mange kanter trenger søketreet?"}
Start med alle seks dørene åpne. Når vi [søker fra A](#search), tegner vi én kant for hver ny node etter A. Da får vi fem kanter. Alle rom er med i treet, så dette er et **spenntre** for grafen.

I en sammenhengende graf med $n$ noder gir både breddesøk og dybdesøk et spenntre med $n-1$ kanter. Roten er den eneste noden som ikke trenger en kant til en forelder.

Stenger vi både AB og DE, må vi starte søket på nytt i den andre komponenten. Vi får ett tre med tre noder og to kanter i hver del. Flere adskilte trær kalles en **skog**. Her har vi $6-2=4$ kanter til sammen, siden to noder er røtter.
:::

::: {.reading-step title="Gå i dybden · Kan vi bruke to farger?"}
Start med den opprinnelige sekskanten med alle dørene åpne. Fargelegg A, C og E blå og B, D og F gule. Alle dørene i sekskanten går mellom et blått og et gult rom. En graf som kan deles i to grupper på denne måten, kalles **bipartitt**.

I brytereksemplet har de blå kodene `000`, `011` og `110` et partall enere. De gule har et oddetall. Når du slår om én bryter, skifter du alltid gruppe.

Legg til døren AC. Nå får vi trekanten A–B–C–A. Hvis A er blå, må B være gul og C blå. Da har AC samme farge i begge ender. En sykel med et odde antall kanter gjør en todeling umulig, for etter et odde antall fargebytter kan vi ikke være tilbake ved startfargen.
:::

::: {.reading-step title="Gå i dybden · Kan to ulike tegninger vise samme graf?"}
Tegn firkanten med kantene AB, BC, CD og DA. Tegn så kantene 13, 32, 24 og 41. Følg de to rundene i samme rekkefølge. Vi kan koble A til 1, B til 3, C til 2 og D til 4. Da svarer hver kant i den ene grafen til en kant i den andre, og det dukker ikke opp noen nye kanter.

En slik kobling der hver node får én partner og naboskap bevares begge veier, kalles en **isomorfi**. Ulike gradslister utelukker en isomorfi. Like grader alene avgjør ikke saken. I en sekskant og i to separate trekanter har alle seks noder grad 2. Men bare i sekskanten kan vi nå alle nodene fra samme startsted.
:::

### Skal du sjekke dørene eller rommene?

Åpne alle de seks opprinnelige dørene igjen. Nå skal du enten teste alle dørlåsene eller sjekke lysene i alle rommene. Kan du bruke samme rute til begge jobbene?

En **Euler-vandring** bruker hver kant akkurat én gang. Den passer hvis du skal sjekke alle dørene. En **Hamilton-sti** besøker hver node akkurat én gang. Den passer hvis du skal sjekke alle rommene. Kan du gå fra siste rom rett tilbake til start, får du en **Hamilton-sykel**.

Runden A–B–C–D–E–F–A er både en lukket Euler-vandring og en Hamilton-sykel. «Lukket» betyr at vi ender der vi startet. Legg nå til døren AC. Den gamle runden besøker fortsatt alle rom, men én dør mangler. Prøv å gå gjennom AC først og deretter hele den gamle runden fra C. Hvor ender du?

::: {.reading-step title="Gå i dybden · Når kan vi avslutte der vi startet?"}
Hver gang du går inn i et rom underveis og så går ut igjen, bruker du to dører. Hvis du avslutter i startrommet, kan alle kantendene pares på denne måten. Hvis du ender et annet sted, står én kantende igjen i startrommet og én i sluttrommet.

For en sammenhengende urettet graf gjelder hele regelen.

- Har alle nodene partallsgrad, finnes en lukket Euler-vandring.
- Har akkurat to noder oddetallsgrad, finnes en åpen Euler-vandring. Den starter i den ene og ender i den andre.
- I alle andre tilfeller er det umulig å bruke hver kant akkurat én gang.

Med den ekstra døren AC får A og C grad 3, mens de andre fortsatt har grad 2. Vi kan gå A–C–D–E–F–A–B–C. Sjekk at hver av de sju dørene er med én gang.
:::

::: {.reading-step title="Gå i dybden · To trekanter som deler ett rom"}
Tegn trekantene ABC og ADE. Vi kan gå A–B–C–A–D–E–A og bruke hver dør akkurat én gang. På en Euler-vandring kan vi godt være innom A flere ganger.

En Hamilton-sykel er umulig. Fjern A fra tegningen. Da står BC og DE igjen uten forbindelse. Hvis det hadde eksistert en Hamilton-sykel, ville resten av den gitt en sammenhengende sti gjennom alle de andre rommene etter at vi tok bort A.

Her har det avgjørende rommet grad 4. Må det alltid være rommet med flest dører? Tegn to separate trekanter og sett inn et nytt rom X med én dør til hver trekant. X har bare grad 2, mens naboene har grad 3. Likevel deler bygningen seg i to hvis vi stenger X.
:::
