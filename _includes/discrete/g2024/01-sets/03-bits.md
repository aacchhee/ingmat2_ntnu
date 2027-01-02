### Hva kan stå på etiketten?

Når en plate er klar til å legges på lager, får den en blå eller gul etikett og skal inn i rom 1, 2 eller 3. På etiketten skriver vi fargen først og romnummeret etterpå. Da har vi et **ordnet par**, for eksempel $(\text{blå},2)$. Plassene i paret har hver sin betydning.

La $F=\{\text{blå},\text{gul}\}$ og $R=\{1,2,3\}$. Alle parene vi kan lage ved å ta én farge fra $F$ og ett rom fra $R$, utgjør det **kartesiske produktet** $F\times R$.

| Farge | Rom 1 | Rom 2 | Rom 3 |
|:--|:--|:--|:--|
| Blå | (blå, 1) | (blå, 2) | (blå, 3) |
| Gul | (gul, 1) | (gul, 2) | (gul, 3) |

Hvis du blir bedt om å **skrive opp** $F\times R$, tar du med alle de seks parene i tabellen. Hvis du bare skal **telle** dem, kan du bruke **produktregelen**. For hver av de to fargene har du tre valg av rom. Dermed er $|F\times R|=2\cdot3=6$.

Nå får du vite at plater med gul etikett bare kan ligge i rom 1. Stryk de to siste rutene i nederste rad. Tre blå par og ett gult gir $3+1=4$ muligheter. Her bruker vi **sumregelen**. Vi kan legge sammen antallene fordi gruppene ikke overlapper.

De to løkkene i koden går gjennom hele det kartesiske produktet. Bare de tillatte parene blir skrevet ut. Hvilket par tror du kommer sist? `or` betyr «eller». Et par slipper gjennom hvis fargen er blå eller romnummeret er 1, også når begge deler stemmer.

```{.pyodide-python}
#| label: discrete-sets-enumerate
for farge in ["blå", "gul"]:
    for rom in [1, 2, 3]:
        par = (farge, rom)
        if farge == "blå" or rom == 1:
            print(par)
```

Bytt rekkefølge på løkkene slik at du velger rom først og farge etterpå. Husk at den innerste løkken skal ha innrykk. Endrer det hvilke par vi får, eller bare rekkefølgen?

::: {.reading-step title="Gå i dybden · Hva om vi snur rekkefølgen i et kartesisk produkt?"}
Vi tar et nytt eksempel med små tall. La $A=\{1,2\}$ og $B=\{2,3\}$. Prøv å skrive opp $A\times B$ og $B\times A$ før du leser videre.

$$
\begin{aligned}
A\times B&=\{(1,2),(1,3),(2,2),(2,3)\},\\
B\times A&=\{(2,1),(2,2),(3,1),(3,2)\}.
\end{aligned}
$$

Begge har fire par. Likevel er det bare $(2,2)$ som går igjen. For at et par skal være med begge steder, må hvert av tallene ligge i både $A$ og $B$. Her er 2 det eneste tallet de har felles.

Prøv å lage to mengder som har to tall felles. Hvor mange par tror du går igjen da?
:::

### Hva forteller tre sifre om en plate?

Tilbake på lageret vil vi få plass til mer enn farge og romnummer på etiketten. Kan vi få med resultatene fra tre prøver også?

En **bit** er et siffer som kan være `0` eller `1`. Vi kan bruke tre biter til å svare på tre spørsmål, i fast rekkefølge. Skriv `1` for ja og `0` for nei. Vi har åtte plater, nummerert fra 1 til 8. Mengden ved hvert spørsmål viser hvilke plater vi kan svare ja for.

1. Har platen riktig størrelse? $A=\{1,2,3,4\}$.
2. Tåler den belastningen? $B=\{3,4,5,6\}$.
3. Har den en sprekk? $C=\{2,4,7\}$.

Plate 2 er med i $A$ og $C$, men mangler i $B$. Da får den koden `101`. Den siste eneren betyr sprekk, så platen skal avvises. For å gå videre må en plate bestå minst én av de to første prøvene og være uten sprekk.

Hvilken kode får plate 4? Figuren starter på `101`. Knappene A, B og C styrer hvert sitt siffer. De mørke sirklene viser hvilke plater som har koden du velger. Finn en kode som flere plater deler, og en kode som ingen har.

```{.jsxgraph iframe_id="discrete-bits" height="235" style="border:0;width:100%;margin:0.6rem auto;"}
{{< include /_includes/site/discrete-board.jsxgraph >}}

const codes = ["100", "101", "110", "111", "010", "010", "001", "000"];
const values = [1, 0, 1];
values.forEach((v, i) => {
    const control = button("", () => {
        values[i] ^= 1;
        toggle(control, "ABC"[i], values[i]);
    });
    toggle(control, "ABC"[i], v);
});
codes.forEach((code, i) => {
    const x = 27 + 38*i;
    const hit = () => code === values.join("");
    circle(x, 29, 16, () => hit() ? teal : "white");
    label(x, 29, i+1, () => hit() ? "white" : ink);
    label(x, 65, bits(code));
});
present(90, () => {
    const code = values.join("");
    const matches = codes.flatMap((c, i) => c === code ? [i+1] : []);
    const allowed = (values[0] || values[1]) && !values[2];
    return `Kode ${bits(code)} · ${allowed ? "Tillatt" : "Avvist"}. Treff blant platene: ${matches.join(", ") || "ingen"}.`;
});
```

Vi valgte en farge og et rom da vi laget par. Nå velger vi tre biter i en bestemt rekkefølge. Tre verdier i fast rekkefølge kalles en **ordnet trippel**. Alle de mulige kodene danner det kartesiske produktet

$$
\{0,1\}\times\{0,1\}\times\{0,1\}=\{0,1\}^3.
$$

Produktregelen gir $2\cdot2\cdot2=8$ koder. I Python kan vi skrive `101` som en **tuppel** `(1, 0, 1)`. En tuppel bevarer rekkefølgen og kan ha samme verdi flere ganger.

Hvor mange av de åtte kodene bør gi klarsignal? I koden betyr `a`, `b` og `c` de tre svarene i samme rekkefølge som over. `and not c` krever at platen er uten sprekk.

Funksjonen `product` fra `itertools` går gjennom det kartesiske produktet, én tuppel om gangen. Med `repeat=3` bruker vi de samme valgene, `0` og `1`, på alle tre plassene. `bool` viser svaret som `True` for ja og `False` for nei.

```{.pyodide-python}
#| label: discrete-sets-codes
from itertools import product

for a, b, c in product([0, 1], repeat=3):
    tillatt = (a or b) and not c
    print((a, b, c), bool(tillatt))
```

Bytt ut `or` med `and`. Hvilke koder mister vi hvis begge prøvene må være bestått? Forklar hvorfor antall tillatte koder kan være forskjellig fra antall godkjente plater.

### Hvor mange delmengder finnes det?

Så langt har bitene fortalt hvordan det gikk med en plate. Nå skal vi planlegge en ny kontroll. Første bit gjelder størrelse, andre bit gjelder belastning. Vi skriver `1` for en prøve vi vil ta, og `0` for en vi vil hoppe over. Med `10` vil vi altså bare sjekke størrelsen.

Vi samler de to prøvene i mengden $S=\{s,b\}$, der $s$ står for størrelse og $b$ for belastning. Hvert utvalg av prøver fra $S$ er en **delmengde** av $S$. Vi kan velge ingen, bare $s$, bare $b$ eller begge. Mengden av alle delmengdene kalles **potensmengden**.

$$
\mathcal P(S)=\{\varnothing,\{s\},\{b\},\{s,b\}\}.
$$

Her betyr $\varnothing$ at vi ikke tar noen prøver. Strekene i $|S|$ forteller hvor mange prøver vi har å velge blant. Hver bitrekke beskriver akkurat ett valg, og hvert valg gir akkurat én bitrekke. For en endelig mengde $S$ gir produktregelen derfor $|\mathcal P(S)|=2^{|S|}$.

::: {.reading-step title="Gå i dybden · Hva skjer når vi tar med en prøve til?"}
De fire valgene for størrelse og belastning kan skrives `00`, `10`, `01` og `11`. Nå kan vi også velge en sprekkontroll. Behold først alle de gamle valgene og sett `0` bak hvert av dem. Da får vi `000`, `100`, `010` og `110`.

Sett så `1` bak hvert av de gamle valgene. Da får vi `001`, `101`, `011` og `111`. Den første gruppen utelater sprekkontrollen, den andre tar den med. Ingen kode får plass i begge grupper, så vi har $4+4=8$ ulike delmengder. Én prøve til dobler altså antallet valg.
:::

I [neste kapittel](discrete-02-logic.qmd#statements) bruker vi én rad per kode for å sjekke om et program følger en regel.
