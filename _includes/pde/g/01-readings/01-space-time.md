### To måter å lese samme tabell på

Vi ser på en 4 cm lang stav. Venstre ende holdes på 60 °C, høyre på 20 °C. Før vi varmer opp venstre ende, er hele staven 20 °C. Ved $t=0$ setter vi venstre ende til 60 °C. Vi bruker temperaturledningstallet $\kappa=0{,}25$ cm²/s fra [fane 1.3](#verification). Tabellen viser beregnede temperaturer i °C. Tallene er grove anslag. Den nøyaktige løsningen av [varmeligningen](#verification) gir omtrent 26 °C ved 1 cm etter 1 s, ikke 30 °C. I [uke 4](pde-04-rod.qmd#euler) skal vi regne ut tabellen selv.

| Tid | 0 cm | 1 cm | 2 cm | 3 cm | 4 cm |
|:---|---:|---:|---:|---:|---:|
| 0 s | 60 | 20 | 20 | 20 | 20 |
| 1 s | 60 | 30 | 20 | 20 | 20 |
| 2 s | 60 | 35 | 22,5 | 20 | 20 |

Les bortover den nederste raden. Da ser du hele staven ved ett tidspunkt. Les så nedover i kolonnen for 1 cm. Da følger du ett sted over tid.

Vi skriver $u(x,t)$ for temperaturen ved posisjonen $x$ cm og tiden $t$ sekunder. Rekkefølgen har betydning. Hva viser tabellen for $u(1,2)$ og $u(2,1)$?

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

Det første tallet er 35. Bytt om verdiene av `x` og `t`. Nå får du 20. Du leser både et annet sted og et annet tidspunkt.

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
