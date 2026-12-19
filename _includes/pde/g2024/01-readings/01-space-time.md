### To måter å lese samme tabell på

Vi måler langs en 4 cm lang stav. Venstre ende holdes på 60 °C, høyre på 20 °C. Tabellen viser beregnede temperaturer i °C. I [uke 4](pde-04-rod.qmd#oppdater) skal vi lage tallene selv.

| Tid | 0 cm | 1 cm | 2 cm | 3 cm | 4 cm |
|:---|---:|---:|---:|---:|---:|
| 0 s | 60 | 20 | 20 | 20 | 20 |
| 1 s | 60 | 30 | 20 | 20 | 20 |
| 2 s | 60 | 35 | 22,5 | 20 | 20 |

Les bortover den nederste raden. Da ser du hele staven ved ett tidspunkt. Les så nedover i kolonnen for 1 cm. Da følger du ett termometer over tid.

Vi skriver $u(x,t)$ for temperaturen ved posisjonen $x$ cm og tiden $t$ sekunder. Rekkefølgen har betydning. Hva blir $u(1,2)$ og $u(2,1)$?

### Finn igjen målingene i Python

Hver liste inne i `maaling` er én rad. Python teller fra null. Vi velger først raden med tiden og deretter kolonnen med stedet. I akkurat denne tabellen er numrene også lik antall sekunder og centimeter.

```{pyodide-python}
#| label: rod-g-data
maaling = [
    [60, 20, 20, 20, 20],
    [60, 30, 20, 20, 20],
    [60, 35, 22.5, 20, 20]
]
x = 1
t = 2
print("Temperatur i grader:", maaling[t][x])
print("Hele staven:", maaling[t])
```

Det første tallet er 35. Bytt om verdiene av `x` og `t`. Nå får du 20. Du leser både et annet termometer og et annet tidspunkt.
