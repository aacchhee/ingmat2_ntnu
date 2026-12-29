### Femten felt i en ring

Et program lagrer én måling om gangen. Skrivepekeren starter i felt 1 og går seks felt fram etter hver lagring. Feltene heter 0 til 14. Etter felt 14 kommer felt 0. Skriv de første seks feltnumrene. Vil programmet noen gang skrive i felt 2?

Ved **divisjon med rest** skriver vi $a=nq+r$ med heltall $q,r$ og $0\le r<n$ for $n>0$. For eksempel er $19=15\cdot1+4$. Pekeren havner altså i felt 4. Å regne med slike rester kalles **modulær aritmetikk**. Når resten er null, sier vi at $n$ deler $a$ og skriver $n\mid a$.

Etter $k$ steg er posisjonen resten av $1+6k$ ved divisjon med 15. Velg steglengde 6 i figuren. Forutsi hva som endrer seg med 5 og 7. Tell antall ulike felt før første gjentakelse.

{{< include /_includes/discrete/g2024/04-periods/figure.html >}}

Resten beregnes med `%` og heltallskvotienten med `//`. Hvilken linje kommer først to ganger hvis du bare ser på restene? Prøv også startverdi $-1$. Husk at resten fortsatt skal være mellom 0 og 14.

```{.pyodide-python}
#| label: discrete-periods-pointer
start = 1
steg = 6
for k in range(16):
    tall = start + steg*k
    print(k, tall // 15, tall % 15)
```

### Regn med rester

Fra felt 13 går vi seks steg til felt 4. Fra felt 4 går vi seks steg til felt 10. Vi får samme svar om vi tar begge stegene i ett regnestykke. Da er $13+2\cdot6=25$, som gir rest 10 ved divisjon med 15. Hvorfor kan vi trekke fra en hel runde underveis?

Vi kan også gange med rester. Ved divisjon med 15 gir $19\cdot17$ samme rest som $4\cdot2$. Bytt først ut 19 med 4. Hvor mange hele runder forsvinner fra produktet?

```{.math-exercise}
#| label: discrete-periods-negative
#| field-labels: Rest
Finn den ikke-negative resten av $-17$ ved divisjon med 5. _[3]
```

::: {.reading-step title="Gå i dybden · Hvorfor kommer vi tilbake?"}
Blant $n+1$ besøk i $n$ felt må to ha samme nummer. Hvis besøk $i$ og $j$ er like med $i<j$, er $(j-i)$ ganger steglengden delelig med $n$. Forklar hvorfor dette også gir en retur til start. Hvilken antakelse om steglengden brukte vi?
:::
