### Hvor havner neste måling?

Tenk deg 15 nummererte felt i minnet, fra 0 til 14. Hvert felt har plass til én måling. Et tall i programmet holder styr på hvor vi skal skrive neste gang. Vi kaller det en **skrivepeker**.

Vi skriver den første målingen i felt 1. Etter hver måling flytter pekeren seg seks felt fram. Etter felt 14 kommer felt 0 igjen, som om feltene lå i en ring.

Med ett steg mener vi hele flyttingen på seks felt. Fra 1 går vi til 7 og så til 13. Hvor havner vi på neste steg? Tell seks felt fra 13, eller regn slik.

$$
13+6=19=1\cdot15+4.
$$

Vi kan trekke fra en hel runde på 15 felt uten å endre hvor vi ender. Det som er igjen, forteller at vi skal skrive i felt 4.

Skriv ned de neste to feltene. Se så på figuren med steglengden satt til 6. Den rødbrune prikken markerer starten. Linjene følger pekeren fra felt til felt. Hvor mange ulike felt rekker vi å bruke før vi er tilbake ved starten?

```{.jsxgraph iframe_id="discrete-periods" height="555" style="border:0;width:100%;margin:0.6rem auto;"}
{{< include /_includes/site/discrete-board.jsxgraph >}}

const step = board.create("slider", [[115, 23], [294, 23], [1, 6, 15]], {
    name: "", withLabel: false, snapWidth: 1, size: 7, fillColor: teal, strokeColor: teal,
    highline: {strokeColor: teal}, baseline: {strokeWidth: 3}, digits: 0
});
label(54, -23, "Steglengde");
const handle = step.rendNode;
handle.setAttribute("role", "slider");
handle.setAttribute("aria-label", "Steglengde");
handle.setAttribute("aria-valuemin", "1");
handle.setAttribute("aria-valuemax", "15");
handle.setAttribute("tabindex", "0");
handle.addEventListener("keydown", event => {
    const n = step.Value();
    const keys = {ArrowLeft: n-1, ArrowDown: n-1, ArrowRight: n+1, ArrowUp: n+1, Home: 1, End: 15};
    if (!(event.key in keys)) return;
    event.preventDefault();
    step.setValue(Math.max(1, Math.min(15, keys[event.key])));
    board.update();
});
function path() {
    const route = [1];
    do route.push((route.at(-1) + step.Value()) % 15);
    while (route.at(-1) !== 1);
    return route;
}
const points = ring(15, 123);
circle(160, 148, 123, "none", "#94afba");
board.create("curve", [[], []], {...fixed, strokeColor: teal, strokeWidth: 3, layer: 2})
    .updateDataArray = function() {
        const route = path();
        this.dataX = route.map(i => points[i][0]);
        this.dataY = route.map(i => -points[i][1]);
        handle.setAttribute("aria-valuenow", String(step.Value()));
    };
points.forEach(([x, y], i) => {
    circle(x, y, 17, () => i === 1 ? rust : path().includes(i) ? teal : "white");
    label(x, y, i, () => path().includes(i) ? "white" : ink);
});
present(296, () => {
    const route = path();
    return `Steg ${step.Value()} · Periode ${route.length-1}. ${route.join(" → ")}`;
});
```

Med steg på seks felt besøker vi 1, 7, 13, 4 og 10. Etter fem steg er vi tilbake i felt 1. Den sjette målingen vil altså skrive over den første. Antall steg før vi er tilbake for første gang, kalles **perioden**. Siden vi alltid går like langt, gjentar hele mønsteret seg.

### Divisjon med rest

Når vi deler 19 på 15, får vi én hel runde og 4 til overs. Vi kaller 1 **kvotienten** og 4 **resten**. Prøv å lese regnestykket den andre veien. Antall hele runder ganger 15, pluss resten, gir oss 19 tilbake. Generelt kan vi dele et heltall $a$ på et positivt heltall $n$ og skrive

$$
a=nq+r,\qquad 0\le r<n.
$$

Her er heltallet $q$ kvotienten. Resten $r$ er et heltall fra 0 til og med $n-1$. Vi skriver $a\bmod n$ for resten. Å regne med slike rester kalles **modulær aritmetikk**. Hvis resten er null, sier vi at $n$ deler $a$ og skriver $n\mid a$. For eksempel er $15\mid30$ fordi $30=15\cdot2$.

### Hva viser de tre kolonnene?

Koden starter i felt 1 med steg på 6, selv om du har flyttet skyveknappen. Etter $k$ steg ville vi stått på $1+6k$ om vi fortsatte langs en tallinje. Raden med `k = 0` viser hvor vi skriver første måling.

Første kolonne viser antall steg. I den andre gir `tall // 15` antall ganger vi har passert fra 14 til 0. I den tredje gir `tall % 15` feltet i ringen. Hvilke tre tall tror du står på raden med `k = 3`?

```{.pyodide-python}
#| label: discrete-periods-pointer
start = 1
steg = 6
for k in range(16):
    tall = start + steg*k
    print(k, tall // 15, tall % 15)
```

Prøv `steg = 5`. Sammenlign med figuren ved å dra skyveknappen til 5. Hvilke felt blir aldri brukt nå? Klarer du å finne en steglengde større enn 1 som bruker alle 15?

::: {.reading-step title="Gå i dybden · Går det an å gå baklengs?"}
Start i felt 1 og gå fire felt bakover. Du passerer 0, 14 og 13 og lander i 12. På tallinjen ender du i $1-4=-3$. Hvordan får vi felt 12 ut av det?

Resten skal ligge mellom 0 og 14. Vi skriver $-3=(-1)\cdot15+12$. Kvotienten er $-1$ og resten 12. Det er derfor `-3 % 15` gir 12 i Python. Prøv `steg = -4` i koden og følg den første passeringen baklengs.
:::
