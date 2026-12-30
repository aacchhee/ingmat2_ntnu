### To veier fra A til E

Vi begynner med alle seks innstillingene fra brytereksemplet, også F. Tegn en sekskant med A, B, C, D, E og F i rekkefølge rundt kanten. Hvert hjørne er en node. Sidene AB, BC, CD, DE, EF og FA er kantene. Vi kan gå begge veier langs hver kant, og hver kant teller som ett steg. Vi skal fra A til E.

På denne tegningen ser du kanskje straks den korte veien via F. Tenk deg nå at du står i A og bare kjenner naboene, altså nodene som ligger ett steg unna. Hvordan kan du lete etter målet uten å overse en snarvei?

En **vandring** er en følge av steg langs kantene. Du kan gå innom samme node flere ganger, som i A–B–A. En **sti** besøker hver node på veien høyst én gang. En **sykel** går tilbake til start uten å gjenta andre noder eller bruke samme kant to ganger. Vi måler lengden i kanter. Stien A–F–E har derfor lengde 2 selv om vi har skrevet tre bokstaver. Avstanden mellom to noder er lengden på en korteste vei mellom dem.

### Bredde-først-søk med kø

I et **bredde-først-søk** (BFS) undersøker vi først alle som er ett steg unna, så alle som er to steg unna, og så videre. Vi kaller avstanden fra A for **nivået**. A er på nivå 0, og B og F er på nivå 1. For å ta nivåene i riktig rekkefølge bruker vi en kø der den som kom først, også får gå først.

Marker A som oppdaget og sett den i køen. Ta den fremste noden ut og se på naboene i alfabetisk rekkefølge. For hver ny nabo gjør du tre ting. Marker den straks, tegn kanten du fant den langs, og sett den bakerst i køen. På den måten kommer hver node inn i køen bare én gang.

| Tatt ut | Kø etterpå | Nye kanter |
|:--|:--|:--|
| Ingen ennå | A | ingen |
| A | B, F | AB, AF |
| B | F, C | BC |
| F | C, E | FE |

Når B er tatt ut, står F foran C. Derfor finner vi E fra F før vi rekker å gå videre fra C. Fullfør køen på papir. Er det C eller E som først finner D?

Kantene vi tegnet da vi fant nye noder, danner **søketreet**. A er roten. Noden som oppdaget en ny node, kalles **forelderen**. Fra E følger vi foreldrene tilbake til F og så til A. Snur vi rekkefølgen, får vi A–F–E. Én kant ville vært enda kortere, men AE finnes ikke.

::: {.reading-step title="Gå i dybden · Hvorfor kan vi stole på det første treffet?"}
Skriv A på nivå 0. B og F havner på nivå 1. Når vi behandler dem, finner vi C og E på nivå 2. Derfra finner vi D på nivå 3.

Se på køen etter B. Alle nodene på nivå 1 som fortsatt venter, står foran nodene som nettopp ble lagt til på nivå 2. Slik fortsetter det på hvert nivå. Når en node på nivå $k$ finner en ny nabo, kjenner vi en vei dit med $k+1$ steg.

Kunne naboen vært nærmere? Da måtte det ha vært en vei der den nest siste noden lå på et nivå lavere enn $k$. Vi har allerede undersøkt alle naboene på de nivåene. Da ville vi funnet noden tidligere. Derfor gir det første treffet korteste avstand målt i antall kanter.
:::

### Dybde-først-søk med stabel

I et **dybde-først-søk** (DFS) går vi videre fra den noden vi nettopp fant. Tenk på en stabel med kort. Det siste kortet vi la på toppen, er det første vi tar av igjen. Stabelen viser veien fra start til der vi står nå.

Tegn sekskanten på nytt. Marker A som oppdaget og legg A på stabelen. Velg den første uoppdagede naboen alfabetisk, marker den, tegn kanten og legg naboen på toppen. Fra A går vi til B. Fra B går vi rett til C, selv om F også var en mulighet fra A. Når toppen ikke har flere uoppdagede naboer, tar vi den av og prøver videre fra den nye toppen.

Følg metoden til stabelen er tom. Hvilken vei brukte du første gang du kom til E? Sammenlign med køen og [sjekk begge trærne i figuren](#model). Velg **Åpne F** hvis F er stengt. Tallene i figuren viser oppdagelsesrekkefølge. Teller du kantene fra A til E i hvert tre, ser du hvor lang vei søket fant. Bare breddesøket garanterer at veien er kortest.

::: {.reading-step title="Gå i dybden · Hva skjer når vi må gå tilbake?"}
Tegn kantene PQ, PR, QS, ST og RT. Alle kan brukes begge veier. Start i P og ta naboene alfabetisk. Med kø får vi først Q og R. Q finner S, og køen blir R, S. R finner så T. Veien P–R–T har to kanter.

Med stabel går vi fra P til Q, videre til S og så til T. Nå står P, Q, S, T på stabelen med T øverst. Veien vår til T har tre kanter. Fra T finner vi også R.

Fjern RT og prøv igjen. Nå er det ingen nye naboer når vi kommer til T i dybdesøket. Vi tar av T, deretter S og Q, som også er ferdige. Først nå er vi tilbake ved P og kan velge R. I breddesøket har vi mistet snarveien via R. S finner T på nivå 3, så den korteste veien er blitt ett steg lengre.
:::

### La koden holde styr på nivåene

Koden kjører et breddesøk fra A i den opprinnelige sekskanten. `stengt = set()` betyr at ingen noder er stengt, uansett hvilke valg du gjorde i figuren. I `nabo` betyr `"BF"` at A har naboene B og F. `pop(0)` henter den fremste i køen, og `append` setter en ny node bakerst. I `avstand` lagrer vi nivået til hver node så snart vi finner den.

Hvilket nivå får D? Kjør koden og prøv så `stengt = {"F"}`. Hva skjer med avstanden til E?

```{.pyodide-python}
#| label: discrete-graphs-levels
nabo = {"A": "BF", "B": "AC", "C": "BD",
        "D": "CE", "E": "DF", "F": "AE"}
stengt = set()
ko = ["A"]
avstand = {"A": 0}
while ko:
    u = ko.pop(0)
    for v in nabo[u]:
        if v not in stengt and v not in avstand:
            avstand[v] = avstand[u] + 1
            ko.append(v)
print(avstand)
```

Prøv også `stengt = {"C", "F"}`. Hvorfor mangler E i utskriften? Tegn en ring rundt alle nodene du kan nå fra A. Hvis ingen åpen kant går ut av ringen, har du et bevis for at målet er uoppnåelig, akkurat som med [filformatene](discrete-03-proof.qmd#transitions).

::: {.reading-step title="Gå i dybden · Når koster to steg mer enn fire?"}
Gå tilbake til sekskanten med alle seks noder åpne. Nå tar AF åtte sekunder og alle andre kanter ett sekund hver. Veien A–F–E tar $8+1=9$ sekunder. Veien A–B–C–D–E tar $1+1+1+1=4$ sekunder.

Køen gir fortsatt en vei med færrest mulige kanter. Men ett nivå lenger ut betyr ikke lenger ett sekund ekstra. Skal vi finne den raskeste veien, må vi ta hensyn til tiden langs hver kant.
:::
