### To køer, én etikettskriver

To tjenester starter jobber ved henholdsvis $1+8i$ og $5+20j$ minutter etter midnatt, med $i,j\ge0$ heltall. Anta først at bare samtidige starter gir konflikt. Når skjer det første gang?

Skriv starttidene i de første 40 minuttene. Hvilket tall finner du i begge radene?

| Tjeneste | Startminutter |
|:--|:--|
| Første | 1, 9, 17, 25, 33 |
| Andre | 5, 25 |

Begge starter ved minutt 25. Etter 40 minutter har første tjeneste gått gjennom fem perioder og andre gjennom to. Hele mønsteret gjentar seg fordi $\operatorname{lcm}(8,20)=40$. Neste samtidige start blir ved minutt 65.

### Kan vi flytte den ene starten?

Lik starttid betyr $1+8i=5+20j$. Vi leter etter hele antall perioder. Det er et eksempel på en **diofantisk ligning**. I tabellen ser vi at $i=3$ og $j=1$ virker.

Flytt andre start fra 5 til 6. Da må $8i-20j=5$. Både 8 og 20 er delelige med 4. Kan differansen bli 5? Sammenlign med grunnen til at skrivepekeren aldri kom til felt 2.

### Starttid og brukstid

En jobb som starter ved $a$ og varer i to minutter, bruker skriveren i $[a,a+2)$. Neste jobb kan begynne akkurat når den første slutter. To slike intervaller overlapper når $|a-b|<2$. Nå kan ett minutts forskjell gi konflikt. Prøv start 6 og deretter 7. Forutsi først hva som skjer rundt minutt 25.

```{.pyodide-python}
#| label: discrete-periods-printer
forskyvning = 6
varighet = 2
for a in range(1, 81, 8):
    for b in range(forskyvning, 81, 20):
        if abs(a - b) < varighet:
            print("Overlapp ved startene", a, b)
```

Ved start 7 bruker den andre tjenesten skriveren fra 7 til 9 og fra 27 til 29 i første periode. Tegn inn jobbene fra den første tjenesten. Sjekk også siste jobb før minutt 40 og første jobb etterpå. Hvorfor holder det å sjekke ett slikt mønster? Hva skjer hvis hver jobb tar tre minutter?

::: {.reading-step title="Gå i dybden · Ulike varigheter"}
La jobbene vare $u$ og $v$ minutter. Tegn to halvåpne intervaller. Vis at overlapp krever både $a<b+v$ og $b<a+u$, og at dette er nok. Prøv å finne en trygg starttid når $u=3$ og $v=1$.
:::

::: {.reading-step title="Gå i dybden · Når blir det kø?"}
Én jobb går fra minutt 2 til 5 og en annen fra 5 til 7. Første jobb slipper skriveren ved 5. Intervallene $[2,5)$ og $[5,7)$ deler ingen minutter.

Flytt andre jobb ett minutt fram til $[4,6)$. Siste start er 4 og første slutt er 5. Jobbene overlapper i $5-4=1$ minutt. Flytter vi starten til 3, blir hele intervallet $[3,5)$ opptatt av begge, altså to minutter.
:::
