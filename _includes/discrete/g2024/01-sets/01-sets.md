### Se etter numrene som går igjen

Vi har åtte metallplater og merker dem med numre fra 1 til 8. Først måler vi om de har riktig størrelse. Så belaster vi dem for å se om de tåler vekten de skal bære. Etter hver prøve skriver vi ned numrene på platene som besto.

- Riktig størrelse gir oss $A=\{1,2,3,4\}$.
- Stor nok bæreevne gir oss $B=\{3,4,5,6\}$.

Vi kaller en samling som $A$ en **mengde**. Hvert av numrene i den er et **element**. I en mengde spiller rekkefølgen ingen rolle. Skulle vi ved et uhell skrive opp plate 3 to ganger på samme liste, er det fortsatt bare én plate.

Se etter nummer 3. Du finner det både i $A$ og i $B$. Vi sier at 3 ligger i **snittet** $A\cap B$. Kan du finne den andre platen som besto begge prøvene? Hvor havner plate 8?

I et **Venn-diagram** tegner vi en sirkel for hver mengde. Legg alt som hører til i begge, i området der sirklene overlapper. Bokstaven $U$ står for alle åtte platene, også dem som ligger utenfor begge sirklene.

```{.jsxgraph iframe_id="discrete-sets" height="378" style="border:0;width:100%;margin:0.6rem auto;"}
{{< include /_includes/site/discrete-board.jsxgraph >}}

const choices = {"Union": [0, 1, 2], "Snitt": [1], "A uten B": [0],
                 "Utenfor A": [2, 3], "Nøyaktig én": [0, 2]};
let current = "Snitt";
const buttons = Object.keys(choices).map(name => button(name, () => select(name)));
function select(name) {
    current = name;
    buttons.forEach(b => b.setAttribute("aria-pressed", String(b.textContent === name)));
}
select(current);
circle(115, 93, 76, "none");
circle(205, 93, 76, "none");
label(93, 40, "A");
label(227, 40, "B");
label(18, 18, "U");
[83, 160, 237, 299].forEach((x, region) => {
    const selected = () => choices[current].includes(region);
    for (let i = 0; i < 2; i++) {
        const y = 75 + 38 * i;
        circle(x, y, 16, teal, teal).setAttribute({visible: selected});
        label(x, y, 2 * region + i + 1, () => selected() ? "white" : ink);
    }
});
present(185, () => current + " · " + choices[current].flatMap(i => [2*i + 1, 2*i + 2]).join(", "));
```

I starten viser figuren snittet. Velg **Union** for å se alle platene som besto minst én prøve. Vi kaller denne samlingen **unionen** av $A$ og $B$. Velg så **Nøyaktig én**. Hvilke to plater mistet fargen? Det er forskjellen mellom «minst én» og «nøyaktig én».

### De samme listene i Python

`3 in A` spør om 3 er med i mengden. `len(A)` teller de ulike numrene. På siste linje finner `&` numrene som er med begge steder, og `^` finner dem som er med bare ett sted. Vi bruker `sorted` så det blir lett å lese av numrene i stigende rekkefølge.

Prøv å skrive begge listene på den siste linjen for hånd før du kjører koden. Hvorfor finner du ikke 8 på noen av dem?

```{.pyodide-python}
#| label: discrete-sets-lists
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(3 in A, len(A))
print(sorted(A & B), sorted(A ^ B))
```

Tenk deg at vi målte plate 5 feil, og at den faktisk har riktig størrelse. Legg 5 til i `A` og kjør på nytt. Hvilken av de to listene på siste linje vokser, og hvilken krymper?

::: {.reading-step title="Gå i dybden · Hvor ble det av de to siste platene?"}
Gå tilbake til de to opprinnelige listene, der plate 5 bare er med i $B$. Vi har fire numre på hver liste. Legger vi bare sammen lengdene, får vi åtte. Men både 3 og 4 er telt to ganger. Da har vi bare sett seks ulike plater, nemlig 1 til 6. De to vi aldri skrev opp, er 7 og 8.

Behold $A=\{1,2,3,4\}$ og se hva som skjer hvis vi bytter ut $B$ med $\{5,6,7,8\}$. Nå teller vi fortsatt fire pluss fire. Ingen numre går igjen, så denne gangen har alle åtte bestått en prøve. Antallet på hver liste alene forteller oss altså ikke hvor mange ulike plater vi har sett.
:::
