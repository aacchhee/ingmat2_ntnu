### Hvem har godkjent rapporten?

Tenk deg at du lager et program for Ada og Bo. De jobber på et laboratorium og vil at programmet skal publisere rapportene deres, altså legge dem ut på nettsiden. Begge kan godkjenne en rapport. Oppdager de en feil etterpå, kan de sette på en sperre. Godkjenningene blir stående.

Ada og Bo forklarer hva de vil at programmet skal gjøre. «Legg ut rapporten hvis **minst én av oss har godkjent den** og **sperren er av**. I alle andre tilfeller må rapporten vente.»

Et **utsagn** er en påstand som enten er sann eller usann. «Har Ada godkjent rapporten?» er et spørsmål. «Ada har godkjent rapporten» er et utsagn. I tabellen får hvert utsagn en bokstav. Vi skriver `1` for sant og `0` for usant.

| Navn | Utsagn | Når verdien er `0` |
|:--|:--|:--|
| $p$ | Ada har godkjent rapporten. | Adas godkjenning mangler. |
| $q$ | Bo har godkjent rapporten. | Bos godkjenning mangler. |
| $s$ | Sperren er på. | Sperren er av. |

Leser du sifrene i rekkefølgen $(p,q,s)$, betyr **`101`** at Ada har godkjent rapporten, Bo har ikke gjort det, og sperren er på. Hva vil du at programmet skal gjøre da?

### Hvor står parentesen?

La oss oversette regelen til symboler. «Ada eller Bo har godkjent» skriver vi $p\lor q$. Det er sant også når begge har godkjent. Tegnet $\neg$ betyr «ikke», så $\neg s$ sier at sperren er av. Vi trenger begge deler samtidig. Derfor setter vi «og» ($\land$) mellom dem.

La $K$ stå for **kravet** til Ada og Bo. Når vi leser koden, oppdager vi at en parentes har havnet et annet sted. Vi bruker $F$ om det programmet **faktisk** sjekker.

$$
\begin{aligned}
K &= (p\lor q)\land\neg s \\
F &= p\lor(q\land\neg s)
\end{aligned}
$$

Les det som står i parentesen først. I $K$ spør vi om minst én har godkjent, og så sjekker vi sperren. I $F$ gjelder sperren bare for Bos godkjenning. Hva skjer da hvis Ada har sagt ja?

En **sannhetstabell** viser alle kombinasjonene av sant og usant og hva hvert uttrykk gir. Tre valg med to muligheter hver gir $2\cdot 2\cdot 2=8$ rader. I de to siste kolonnene betyr `1` «legg ut rapporten» og `0` «hold den tilbake».

Start med `000`. Trykk på **Ada** og så på **Sperre**. Nå er rad `101` markert. Hva står det i kolonnene $K$ og $F$? Tegnet $\ne$ markerer radene der svarene er ulike.

```{.jsxgraph iframe_id="discrete-logic" height="548" style="border:0;width:100%;margin:0.6rem auto;"}
{{< include /_includes/site/discrete-board.jsxgraph >}}

const headers = ["p", "q", "s", "K", "F"];
const x = [32, 78, 124, 211, 265];
const rows = Array.from({length: 8}, (_, i) => {
    const p = i >> 2, q = (i >> 1) & 1, s = i & 1;
    return [p, q, s, Number((p || q) && !s), Number(p || (q && !s))];
});
let row = 0;
["Ada (p)", "Bo (q)", "Sperre (s)"].forEach((name, i) => {
    const control = button("", () => {
        row ^= 4 >> i;
        toggle(control, name, rows[row][i]);
    });
    toggle(control, name, 0);
});
headers.forEach((h, i) => label(x[i], 21, h));
rows.forEach((values, j) => {
    const y = 54 + j*31;
    board.create("polygon", [[6, 15-y], [314, 15-y], [314, -y-15], [6, -y-15]], {
        ...fixed, vertices: {visible: false}, borders: {visible: false},
        fillColor: "#d4efeb", fillOpacity: 1, visible: () => j === row
    });
    label(12, y, () => j === row ? "›" : "");
    values.forEach((v, i) => label(x[i], y, bits(v)));
    if (values[3] !== values[4]) label(298, y, "≠", rust);
});
present(298, () => {
    const [p, q, s, k, f] = rows[row];
    const approval = p ? (q ? "Begge har godkjent" : "Bare Ada har godkjent")
                       : (q ? "Bare Bo har godkjent" : "Ingen har godkjent");
    return `Rad ${bits([p, q, s].join(""))} · ${approval}. Sperren er ${s ? "på" : "av"}. ` +
           `Krav ${bits(k)}, system ${bits(f)}. ${k === f ? "Samsvar." : "Avvik!"}`;
});
```

På `101` får vi $K=0$ og $F=1$. Trykk på **Bo** også. På **`111`** har begge godkjent, men sperren er fortsatt på. Programmet legger ut rapporten også her. Dette er de eneste to avvikene. Med sperren av ser begge reglene bare etter en godkjenning. Med sperren på gir $K$ alltid `0`, mens $F$ gir akkurat verdien av $p$.

::: {.reading-step title="Gå i dybden · Hvorfor virker sperren for Bo?"}
Bytt om godkjenningene på `101`. Nå har bare Bo sagt ja. Det gir `011`, og sperren er fortsatt på, så $\neg s=0$.

- Kravet gir $(0\lor1)\land0=1\land0=0$.
- Programmet gir $0\lor(1\land0)=0\lor0=0$.

I programmet står Bos godkjenning i samme parentes som $\neg s$. Adas godkjenning står utenfor. Hadde vi bare prøvd med Bo, kunne vi lett ha trodd at sperren virket hver gang.
:::

### Se det i Python

Koden starter på `101` igjen. Python skriver `True` for sant og `False` for usant. Her betyr `or` «eller», `and` «og» og `not` «ikke». Linjen med `Krav` regner ut $K$, og linjen med `System` regner ut $F$. Hvilken linje tror du skriver ut `True` for `101`? Kjør koden, bytt så om verdiene til `p` og `q` og forklar forskjellen med navnene Ada og Bo.

```{.pyodide-python}
#| label: discrete-logic-one-row
p, q, s = True, False, True
print("Krav", (p or q) and not s)
print("System", p or (q and not s))
```

Hvordan kan vi vite om to regler alltid gir samme svar? Det undersøker vi i [Sannhetstabeller og ekvivalens](#truth).
