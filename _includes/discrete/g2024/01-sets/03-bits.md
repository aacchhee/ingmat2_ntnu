### Hva kan stå på etiketten?

En plate får en blå eller gul etikett og skal inn i rom 1, 2 eller 3. På etiketten skriver vi fargen først og romnummeret etterpå. Da har vi et **ordnet par**, for eksempel $(\text{blå},2)$. Plassene i paret har hver sin betydning.

La $F=\{\text{blå},\text{gul}\}$ og $R=\{1,2,3\}$. Alle parene vi kan lage ved å ta én farge fra $F$ og ett rom fra $R$, utgjør det **kartesiske produktet** $F\times R$.

| Farge | Rom 1 | Rom 2 | Rom 3 |
|:--|:--|:--|:--|
| Blå | (blå, 1) | (blå, 2) | (blå, 3) |
| Gul | (gul, 1) | (gul, 2) | (gul, 3) |

For hver av de to fargene har vi tre valg av rom. **Produktregelen** gir derfor $2\cdot3=6$ par.

Nå får du vite at gule plater bare kan ligge i rom 1. Stryk de to siste rutene i nederste rad. Tre blå par og ett gult gir $3+1=4$ muligheter. Her bruker vi **sumregelen**. Vi kan legge sammen antallene fordi gruppene ikke overlapper.

Hvilket par tror du kommer sist når du kjører koden? `or` betyr «eller». Et par slipper gjennom hvis fargen er blå eller romnummeret er 1, også når begge deler stemmer.

```{.pyodide-python}
#| label: discrete-sets-enumerate
for farge in ["blå", "gul"]:
    for rom in [1, 2, 3]:
        par = (farge, rom)
        if farge == "blå" or rom == 1:
            print(par)
```

Bytt rekkefølge på løkkene slik at du velger rom først og farge etterpå. Husk at den innerste løkken skal ha innrykk. Endrer det hvilke par vi får, eller bare rekkefølgen?

### Hva forteller tre sifre om en plate?

En **bit** er et siffer som kan være 0 eller 1. Vi kan bruke tre biter til å svare på tre spørsmål, i fast rekkefølge. Skriv 1 for ja og 0 for nei.

1. Har platen riktig størrelse? $A=\{1,2,3,4\}$.
2. Tåler den belastningen? $B=\{3,4,5,6\}$.
3. Har den en sprekk? $C=\{2,4,7\}$.

Plate 2 er med i $A$ og $C$, men mangler i $B$. Da får den koden 101. Den siste eneren betyr sprekk, så platen skal avvises. For å gå videre må en plate bestå minst én av de to første prøvene og være uten sprekk.

Hvilken kode får plate 4? Trykk på knappene for å bytte ett siffer om gangen. Finn en kode som flere plater deler, og en kode som ingen har.

{{< include /_includes/discrete/g2024/01-sets/bits.html >}}

Med to valg på hver av tre plasser har vi $2\cdot2\cdot2=8$ mulige koder. Vi skriver mengden av alle kodene som $\{0,1\}^3$. I Python kan vi skrive 101 som en **tuppel** `(1, 0, 1)`. En tuppel bevarer rekkefølgen og kan ha samme verdi flere ganger.

Hvor mange av de åtte kodene bør gi klarsignal? `product` lager kodene på samme måte som tre løkker inni hverandre. `bool` viser svaret som `True` for ja og `False` for nei.

```{.pyodide-python}
#| label: discrete-sets-codes
from itertools import product

for a, b, c in product([0, 1], repeat=3):
    tillatt = (a or b) and not c
    print((a, b, c), bool(tillatt))
```

Bytt ut `or` med `and`. Hvilke koder mister vi hvis begge prøvene må være bestått? Forklar hvorfor antall tillatte koder kan være forskjellig fra antall godkjente plater.

### Hvor mange delmengder finnes det?

Vi skal velge hvilke prøver vi vil gjennomføre. Kall de to prøvene $A$ og $B$ og sett $S=\{A,B\}$. Vi kan velge ingen, bare $A$, bare $B$ eller begge. Mengden av alle delmengdene kalles **potensmengden**.

$$
\mathcal P(S)=\{\varnothing,\{A\},\{B\},\{A,B\}\}.
$$

For hver prøve velger vi om den skal med eller ut. Hver bitrekke beskriver akkurat ett valg, og hvert valg gir akkurat én bitrekke. For en endelig mengde $S$ gir produktregelen derfor $|\mathcal P(S)|=2^{|S|}$.

::: {.reading-step title="Gå i dybden · Hva skjer når vi tar med en prøve til?"}
De fire valgene for $A$ og $B$ kan skrives 00, 10, 01 og 11. Nå kan vi også velge en sprekkontroll $C$. Behold først alle de gamle valgene og sett 0 bak hvert av dem. Da får vi 000, 100, 010 og 110.

Sett så 1 bak hvert av de gamle valgene. Da får vi 001, 101, 011 og 111. Den første gruppen utelater sprekkontrollen, den andre tar den med. Ingen kode får plass i begge grupper, så vi har $4+4=8$ ulike delmengder. Én prøve til dobler altså antallet valg.
:::

I [neste kapittel](discrete-02-logic.qmd#statements) bruker vi én rad per kode for å sjekke om et program følger en regel.
