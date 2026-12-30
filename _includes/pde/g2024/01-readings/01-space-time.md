### To måter å lese samme tabell på

En stav er 4 cm lang og holder først 20 °C. Fra $t=0$ holder vi venstre ende på 60 °C og høyre på 20 °C. Tabellen viser beregnede temperaturer i °C med $\kappa=0{,}25$ cm²/s. I [kapittel 4](pde-04-rod.qmd#euler) lager vi tabellen selv.

| Tid | 0 cm | 1 cm | 2 cm | 3 cm | 4 cm |
|:---|---:|---:|---:|---:|---:|
| 0 s | 60 | 20 | 20 | 20 | 20 |
| 1 s | 60 | 30 | 20 | 20 | 20 |
| 2 s | 60 | 35 | 22,5 | 20 | 20 |

Les bortover den nederste raden. Da ser du hele staven ved ett tidspunkt. Les så nedover i kolonnen for 1 cm. Da følger du ett sted over tid.

Vi skriver $u(x,t)$ for temperaturen ved posisjonen $x$ cm og tiden $t$ sekunder. Rekkefølgen har betydning. Hva viser tabellen for $u(1,2)$ og $u(2,1)$?

Velg **Kjør** i kodevinduet nedenfor. Det kan ta litt tid første gang. Finn igjen det første tallet i tabellen.

### Finn igjen tallene i Python

Hver liste inne i `tabell` er én rad. Python teller fra null. Vi velger først raden med tiden og deretter kolonnen med stedet. I akkurat denne tabellen er numrene også lik antall sekunder og centimeter.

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

Bytt til `x = 2` og `t = 1`. Pek på riktig rute før du kjører igjen. Forklar hvorfor $u(1,2)$ og $u(2,1)$ gir ulike temperaturer.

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
