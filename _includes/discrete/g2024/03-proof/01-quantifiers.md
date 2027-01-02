### Må vi beholde begge programmene?

Mappen inneholder tre filer som vi kaller A, B og C. Du prøver to programmer på hver fil. Program X kan bare åpne A og B. Program Y kan bare åpne B og C. Hvis noen ber deg åpne én fil om gangen, får du det alltid til. Men hvilket program ville du valgt hvis du måtte bestemme deg *før* du fikk vite hvilken fil du skulle åpne?

I tabellen har hver fil en rad og hvert program en kolonne. En leser er her et program som kan åpne filen. Vi skriver `1` hvis programmet kan lese filen og `0` ellers. Se først langs radene. Har hver fil minst én ener? Se så nedover kolonnene. Har noen av programmene bare enere?

```{.jsxgraph iframe_id="discrete-proof" height="415" style="border:0;width:100%;margin:0.6rem auto;"}
{{< include /_includes/site/discrete-board.jsxgraph >}}

const cells = [[1, 0], [1, 1], [0, 1]];
const hasReader = row => row.some(Boolean);
const readsAll = j => cells.every(row => row[j]);
const answer = value => value ? "Ja" : "Nei";
label(261, 24, "Minst én");
label(34, 184, "Alle");
[102, 182].forEach((x, j) => {
    label(x, 24, "XY"[j]);
    label(x, 184, () => answer(readsAll(j)));
});
cells.forEach((row, i) => {
    const y = 60 + i*40;
    label(34, y, "ABC"[i]);
    label(261, y, () => answer(hasReader(row)));
    row.forEach((value, j) => {
        const name = "ABC"[i] + " · " + "XY"[j];
        const control = button("", () => {
            row[j] ^= 1;
            toggle(control, name, row[j]);
        });
        toggle(control, name, value);
        circle(102 + 80*j, y, 16, () => row[j] ? teal : "white");
        label(102 + 80*j, y, () => bits(row[j]), () => row[j] ? "white" : ink);
    });
});
present(210, () => "Leser for hver fil? " + answer(cells.every(hasReader)) +
                   ". Én leser for alle? " + answer([0, 1].some(readsAll)) + ".");
```

A kan åpnes med X, B med begge og C med Y. Det finnes altså et program for hver fil. Likevel mangler X støtte for C, og Y mangler støtte for A. Ingen av dem klarer alle tre alene. Trykk på **C · X** for å gi X støtte for C. Hvilket av de to svarene under tabellen endrer seg?

### Hva får vi velge først?

Vi vil skrive ned de to spørsmålene uten å nevne alle filene og programmene hver gang. La $f$ stå for en fil og $p$ for et program. Vi forkorter «program $p$ kan lese fil $f$» til $L(f,p)$. En slik setning med ledige plasser kaller vi et **predikat**. Når vi fyller inn begge plassene, kan vi slå opp svaret i tabellen. For eksempel er $L(A,X)$ sann og $L(A,Y)$ usann.

Symbolene $\forall$ og $\exists$ kalles **kvantorer**. Les $\forall$ som «for alle» og $\exists$ som «det finnes minst én». Vi velger filen $f$ blant A, B og C og programmet $p$ blant X og Y.

$$
\forall f\,\exists p\,L(f,p)
$$

**For hver fil finnes det et program som kan lese den.** Her velger vi fil først. Vi kan velge et nytt program for hver rad.

$$
\exists p\,\forall f\,L(f,p)
$$

**Det finnes ett program som kan lese alle filene.** Her velger vi program først. Vi må holde oss i samme kolonne hele veien.

### Les løkkene innenfra

Koden starter med den opprinnelige tabellen, uansett hva du trykket på i figuren. Her kan X ennå ikke lese C. Hver ener i tabellen blir et par i `par`, med filen først og programmet sist. `leser(f, p)` gir `True` hvis paret er med og `False` ellers.

`any` gir ja hvis minst ett av svarene er sant. `all` krever at alle er sanne.

Følg den første `print`-linjen for filen C. Først prøver `any` X, så Y. Y kan lese filen, så vi har et ja for C. Den ytre `all` trenger et slikt ja for hver fil. På neste linje spør vi i stedet om ett program får ja på alle filer.

Hva venter du at de to linjene skriver ut? Kjør koden. Legg så til `("C", "X")` i `par` og kjør på nytt. Hvilken av de to linjene endrer seg når du gir X støtte for C?

```{.pyodide-python}
#| label: discrete-proof-readers
filer = ["A", "B", "C"]
programmer = ["X", "Y"]
par = {("A", "X"), ("B", "X"), ("B", "Y"), ("C", "Y")}

def leser(f, p):
    return (f, p) in par

print(all(any(leser(f, p) for p in programmer) for f in filer))
print(any(all(leser(f, p) for f in filer) for p in programmer))
```

::: {.reading-step title="Gå i dybden · Kan begge rommene bestilles samtidig?"}
Vi får de samme to spørsmålene når vi bestiller møterom. Bytt ut filene med to rom og programmene med tre mulige møtetider, klokka 9, 10 og 11. For det første rommet viser kalenderen `[0, 1, 0]`. For det andre viser den `[1, 0, 1]`. Her betyr `1` at rommet er ledig.

Trenger vi en tid for hvert rom, kan vi ta det første klokka 10 og det andre klokka 9. Begge rader har minst én ener.

Skal møtene gå samtidig, må vi sjekke én tid om gangen. Klokka 9 er første rom opptatt. Klokka 10 er andre rom opptatt. Klokka 11 er første rom opptatt igjen. Vi har brukt opp alle tidene uten å finne en felles tid.

Hvis møtet i andre rom klokka 10 avlyses, får vi to enere i kolonnen for klokka 10. Nå har vi en felles tid. Vi hadde allerede en tid for hvert rom, så det første svaret er uendret.
:::
