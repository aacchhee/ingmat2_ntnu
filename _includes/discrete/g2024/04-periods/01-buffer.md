### Følg pekeren

Et lager har 15 felt fra 0 til 14. Vi starter i felt 1 og går seks felt fram om gangen. Etter 14 kommer 0. Skriv de neste fem feltene. Når er du tilbake?

{{< include /_includes/discrete/g2024/04-periods/figure.html >}}

Etter tre steg får vi $1+3\cdot6=19$. Siden $19=15+4$, er vi i felt 4. I Python gir `%` resten og `//` antall hele runder. Forutsi hva som skjer med steglengde 5.

```{.pyodide-python}
#| label: discrete-periods-pointer
start = 1
steg = 6
for k in range(16):
    tall = start + steg*k
    print(k, tall // 15, tall % 15)
```

**Til prosjektet.** Tegn én runde eller en tidslinje. Velg startpunkt og steglengde eller to faste tidsintervaller. Forutsi når mønsteret gjentar seg, og prøv det. Skal dere sammenligne to tidsplaner, marker også hvor lenge hver aktivitet varer.
