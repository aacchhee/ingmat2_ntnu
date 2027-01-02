### Hvilken bryter vil du ta først?

Tre brytere står på rekke. Vi skriver `0` for av og `1` for på, fra venstre mot høyre. Alle er av til å begynne med, så vi starter i `000`. Målet er `110`. Du skal altså slå på de to første bryterne.

Du får bare slå om én bryter om gangen. Av hensyn til utstyret må du unngå `010` og `101`, også underveis. Prøv å slå på den midterste bryteren først på papiret. Hvilken innstilling får du? Hva om du begynner med den første?

Vi gir hver lovlig innstilling et navn, så blir det lettere å tegne.

| Navn | A | B | C | D | E | F |
|:--|:--|:--|:--|:--|:--|:--|
| Kode | `000` | `001` | `011` | `111` | `110` | `100` |

Tegn en prikk for hver innstilling. Vi kaller prikkene **noder**. Hvis du kan gå direkte fra én innstilling til en annen, trekker du en strek mellom dem. Streken kalles en **kant**. Til sammen er nodene og kantene en **graf**.

Fra A kan du gå til B ved å slå på den siste bryteren. Du kan også gå til F ved å slå på den første. B og F er derfor **naboene** til A. Fortsett fra B og F til du har fått med alle kantene. Hvor mange steg trenger du fra A til E?

### Følg et søk i figuren

Et søk er en måte å lete systematisk etter en vei fra A til E på. Vi begynner med A som eneste kjente node. De tynne strekene viser hvilke steg som er mulige. Velg **Neste** for å oppdage én ny node. Tallet ved bokstaven viser når noden ble oppdaget. En tykk strek viser hvilken kant vi brukte for å finne den. Til sammen kalles disse strekene og nodene de forbinder for **søketreet**.

Vi prøver to **algoritmer**, altså to oppskrifter for hvordan søket skal gå fram. Vi starter med **bredde-først-søk** (BFS), som først finner alle naboene til A. Når du ser E, kan du følge de tykke strekene bakover til A. Trykk så på **BFS** for å bytte til **dybde-først-søk** (DFS). Nå følger søket én vei så langt det kan før det går tilbake. Begge velger naboer alfabetisk når de har flere valg.

```{.jsxgraph iframe_id="discrete-graphs" height="548" style="border:0;width:100%;margin:0.6rem auto;"}
{{< include /_includes/site/discrete-board.jsxgraph >}}

const names = "ABCDEF", points = ring(6, 109);
let depth = false, closed = false, count = 1, seen, tree;
const method = button("BFS", () => { depth = !depth; search(1); });
const gate = button("Steng F", () => { closed = !closed; search(1); });
const back = button("Forrige", () => search(count-1));
const next = button("Neste", () => search(count+1));
function search(n) {
    count = n;
    method.textContent = depth ? "DFS" : "BFS";
    method.setAttribute("aria-label", `Viser ${method.textContent}. Bytt til ${depth ? "BFS" : "DFS"}`);
    gate.textContent = closed ? "Åpne F" : "Steng F";
    const neighbors = {A: "BF", B: "AC", C: "BD", D: "CE", E: "DF", F: "AE"};
    const order = ["A"], edges = [];
    function expand(node) {
        for (const v of neighbors[node]) {
            if ((closed && v === "F") || order.includes(v)) continue;
            order.push(v);
            edges.push(node + "–" + v);
            if (depth) expand(v);
        }
    }
    if (depth) expand("A");
    else for (const node of order) expand(node);
    seen = order.slice(0, n);
    tree = edges.slice(0, n-1);
    back.disabled = n === 1;
    next.disabled = n === order.length;
}
search(1);
points.forEach(([x, y], i) => {
    const j = (i+1) % 6, a = names[i], b = names[j];
    edge(points[i], points[j], "#93aab5", 2, () => !closed || i < 4);
    edge(points[i], points[j], teal, 7, () => tree.includes(a+"–"+b) || tree.includes(b+"–"+a));
    const visible = () => !closed || a !== "F";
    circle(x, y, 25, () => seen.includes(a) ? teal : "white").setAttribute({visible});
    label(x, y, () => seen.includes(a) ? a + (seen.indexOf(a)+1) : a,
        () => seen.includes(a) ? "white" : ink).setAttribute({visible});
});
present(296, () => `${method.textContent} · ${closed ? "F stengt" : "F åpen"}. ` +
    `Oppdaget ${seen.join(", ")}. Kanter i søketreet: ${tree.join(", ") || "ingen ennå"}.`);
```

Hvor mange kanter er det fra A til E langs de tykke strekene med hver av metodene? Velg **Steng F** for å gjøre også innstillingen `100` forbudt. Da begynner søket på nytt i A. Prøv begge metodene igjen. I [BFS og DFS](#search) kan du følge søkene for hånd.

### La Python finne naboene

Koden starter med alle de seks lovlige innstillingene. F er med her selv om du stengte F i figuren.

Sammenlign `000` og `001` ett siffer om gangen. Bare det siste sifferet er ulikt. To koder er naboer akkurat når de skiller seg i ett siffer. I koden er `u` og `v` navn på de to nodene vi sammenligner. `zip` stiller sifrene parvis, `!=` spør om de er ulike, og `sum` teller hvor mange ganger svaret er ja.

Hvilke naboer tror du programmet skriver ut for A og E? Kjør det og sjekk mot tegningen din.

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

Ta bort `"F": "100"` fra `koder` og kjør på nytt. Hvilke to noder mister en nabo? Se om det stemmer med det du så da du stengte F i figuren.

::: {.reading-step title="Gå i dybden · Hvordan vet vi at veien er kortest?"}
Start og mål er `000` og `110`. De to første sifrene må begge endres, og vi får bare endre ett om gangen. Det setter en nedre grense på to steg.

Veien $000\to100\to110$ bruker akkurat to steg. Den er derfor så kort som det er mulig å få den. Den andre rekkefølgen ville gitt $000\to010\to110$, som går innom en forbudt innstilling.

Stenger vi også `100`, må første steg gå til `001`. Da har vi slått på siste bryter og må slå den av igjen før vi er i mål. I tillegg må vi fortsatt slå på de to første. Det krever minst fire steg. Ruten $000\to001\to011\to111\to110$ viser at fire er nok.
:::
