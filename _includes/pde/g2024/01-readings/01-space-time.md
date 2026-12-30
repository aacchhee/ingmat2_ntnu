### To måter å lese samme tabell på

Staven er 4 cm lang. Før vi begynner, holder hele staven 20 °C. Når vi starter klokka, setter vi venstre ende til 60 °C og holder høyre ende på 20 °C. Her er temperaturene i grader celsius fra en enkel beregning.

| Tid | 0 cm | 1 cm | 2 cm | 3 cm | 4 cm |
|:---|---:|---:|---:|---:|---:|
| 0 s | 60 | 20 | 20 | 20 | 20 |
| 1 s | 60 | 30 | 20 | 20 | 20 |
| 2 s | 60 | 35 | 22,5 | 20 | 20 |

Sett fingeren på kolonnen for 1 cm. Her går temperaturen fra 20 til 30 og så til 35 grader. Du har fulgt ett sted i to sekunder. Les nå bortover den nederste raden. Hvor varmt er det midt på staven etter to sekunder?

Vi skriver $u(x,t)$ for temperaturen ved posisjonen $x$ cm og tiden $t$ sekunder. Rekkefølgen har betydning. Hva viser tabellen for $u(1,2)$ og $u(2,1)$?

### Finn igjen tallene i Python

I $u(1,2)$ sier vi **sted først**. I Python har vi lagt inn én liste for hver rad i tabellen. Vi velger derfor **tid først** for å finne raden, så sted for å finne kolonnen.

Python teller fra null. Her begynner både klokka og linjalen på null, med ett sekund mellom radene og én centimeter mellom kolonnene. Hva tror du `tabell[2][1]` gir? Velg **Kjør** og sammenlign med tabellen. Det kan ta litt tid første gang.

```{.pyodide-python}
#| label: pde-readings-table-lookup
tabell = [
    [60, 20, 20, 20, 20],
    [60, 30, 20, 20, 20],
    [60, 35, 22.5, 20, 20]
]
x = 1
t = 2
print("Temperatur i grader:", tabell[t][x])
print("Hele staven:", tabell[t])
```

Du skal finne igjen 35 °C i den nederste raden. Bytt til `x = 2` og `t = 1`. Pek på riktig rute før du kjører igjen. Forklar hvorfor $u(1,2)$ og $u(2,1)$ gir ulike temperaturer.

::: {.reading-step title="Gå i dybden · Hvor finner vi temperaturen etter seks sekunder?"}
Vi setter et termometer for hver andre centimeter langs en stav. Nå leser vi av hvert tredje sekund. Her er et tenkt sett med temperaturer i °C.

| Tid | 0 cm | 2 cm | 4 cm |
|:---|---:|---:|---:|
| 0 s | 60 | 20 | 20 |
| 3 s | 60 | 24 | 20 |
| 6 s | 60 | 29 | 20 |

Hva er $u(2,6)$? Sett fingeren på **2 cm** og følg kolonnen ned til **6 s**. Der står det 29 °C.

Tenk deg at vi legger bare temperaturene inn i en liste med navnet `tabell`. Python teller fra null. Seks sekunder er to tidssteg, og to centimeter er ett steg langs staven. Derfor finner vi temperaturen i `tabell[2][1]`. Hva finner du i `tabell[1][2]`? Da er vi ved høyre ende etter tre sekunder, der det er 20 °C.
:::

I [kapittel 4](pde-04-rod.qmd#euler) skal vi regne ut radene selv. Først skal vi se hva vi kan lære av forskjellen mellom to nabotall.
