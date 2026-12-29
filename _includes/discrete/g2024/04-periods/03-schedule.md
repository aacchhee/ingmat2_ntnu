### To køer, én etikettskriver

To tjenester starter jobber ved henholdsvis $1+8i$ og $5+20j$ minutter etter midnatt, med $i,j\ge0$ heltall. Anta først at bare samtidige starter gir konflikt. Når skjer det første gang?

Vi trenger $8i-20j=4$. Siden $\gcd(8,20)=4$, kan vi dele med 4 og få $2i-5j=1$. Med $j=0$ går det ikke. Med $j=1$ får vi $i=3$. Begge starter ved minutt 25. Alle løsningene er $i=3+5t$, $j=1+2t$ for heltall $t\ge0$ når vi krever ikke-negative indekser. Neste møte er 40 minutter senere, etter $\operatorname{lcm}(8,20)$.

Flytt andre start fra 5 til 6. Høyresiden blir 5. Kan en differanse av to multipler av 4 bli 5? Dette er samme spørsmål som om skrivepekeren kan nå et bestemt felt.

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

Hvis andre tjeneste starter ved 7, er alle startforskjeller kongruente med 2 modulo 4. Ingen er $-1,0,1$. Dette beviser at planen holder også etter minutt 80. Hvilken del av argumentet slutter å virke ved tre minutters brukstid?

::: {.reading-step title="Gå i dybden · Ulike varigheter"}
La jobbene vare $u$ og $v$ minutter. Tegn to halvåpne intervaller. Vis at overlapp krever både $a<b+v$ og $b<a+u$, og at dette er nok. Skriv vilkåret som et intervall for $a-b$. Undersøk alle startrester modulo 4 når $u=3$ og $v=1$.
:::
