### To køer, én etikettskriver

Tenk deg at to avdelinger skal skrive ut etiketter. De deler én skriver som bare kan gjøre én jobb om gangen. Den første sender en jobb ett minutt etter midnatt og deretter hvert åttende minutt. Den andre begynner fem minutter etter midnatt og sender en jobb hvert tjuende minutt. Begge sender jobbene til avtalt tid selv om skriveren er opptatt. Med «start» mener vi tidspunktet avdelingen vil begynne å skrive ut.

Se først bort fra hvor lang tid utskriftene tar. Når ber begge avdelingene om skriveren samtidig for første gang?

| Avdeling | Starter de første 40 minuttene etter midnatt |
|:--|:--|
| Første | 1, 9, 17, 25, 33 |
| Andre | 5, 25 |

Begge starter ved minutt 25. Tiden mellom to jobber fra samme avdeling kaller vi en periode. Legger vi til 40 minutter, har første avdeling gått gjennom fem perioder på 8 minutter og andre gjennom to på 20 minutter. Dette er det korteste tidsrommet som inneholder et helt antall av begge perioder, altså minste felles multiplum $\operatorname{lcm}(8,20)=40$. Hele mønsteret gjentar seg. Neste felles start er derfor ved minutt 65.

### Kan vi flytte den ene starten?

La $i$ og $j$ telle hvor mange perioder det har gått siden hver avdeling begynte. Vi starter tellingen på 0. En felles start betyr at

$$
1+8i=5+20j.
$$

Vi leter etter løsninger i heltall. En slik ligning kalles en **diofantisk ligning**. Her trenger vi også $i,j\ge0$. Ved minutt 25 har vi $i=3$ og $j=1$.

Flytt den andre avdelingens første jobb fra minutt 5 til minutt 6. Periodene er fortsatt 8 og 20 minutter. For å få samtidig start må vi nå ha $1+8i=6+20j$, altså $8i-20j=6-1=5$. Både 8 og 20 er delelige med 4. Da er differansen på venstre side også delelig med 4, og den kan aldri bli 5. Vi har blitt kvitt alle samtidige starter.

### Men skriveren er jo fortsatt opptatt

Behold den nye tidsplanen der avdelingene begynner ved minutt 1 og 6. La hver jobb vare i to minutter. Ved minutt 25 starter en jobb fra første avdeling. Ved minutt 26 vil den andre avdelingen starte en jobb. Skriveren blir først ledig ved 27, så nå blir det kø likevel.

Kall de to ønskede starttidene $a$ og $b$, målt i minutter etter midnatt. En jobb som starter ved $a$, bruker skriveren i intervallet $[a,a+2)$. Den kantete parentesen tar med starttidspunktet. Den runde utelater sluttidspunktet, så neste jobb kan starte akkurat da. To like lange jobber overlapper når avstanden mellom startene er mindre enn varigheten. Her betyr det $|a-b|<2$.

I koden er `forskyvning` minuttet da andre avdeling vil starte sin første jobb. `abs(a - b)` gir avstanden mellom startene i minutter. Løkkene skriver ut par av starttider som gir overlapp i løpet av 80 minutter. Hvilke par venter du å se? Kjør koden, sett så `forskyvning = 7` og kjør igjen.

```{.pyodide-python}
#| label: discrete-periods-printer
forskyvning = 6
varighet = 2
for a in range(1, 81, 8):
    for b in range(forskyvning, 81, 20):
        if abs(a - b) < varighet:
            print("Overlapp ved startene", a, b)
```

Med start ved 7 går den andre avdelingens jobber fra 7 til 9 og fra 27 til 29 i den første perioden. Den første avdelingen kan starte akkurat ved 9 og bli ferdig med en annen jobb akkurat ved 27. Sjekk også siste jobb før minutt 40 og første etterpå. Når du har kontrollert alle nabopar, også over denne grensen, gjentar de samme avstandene seg. Hva skjer hvis du øker `varighet` til 3?

::: {.reading-step title="Gå i dybden · Hvor lenge er det kø?"}
Se på to enkeltjobber uten resten av tidsplanen. Den første går fra minutt 2 til 5, og den andre er planlagt fra 5 til 7. Første jobb slipper skriveren ved 5. Intervallene $[2,5)$ og $[5,7)$ deler ingen tid.

La andre jobb starte ett minutt tidligere, så den vil bruke skriveren i $[4,6)$. Siste start er 4 og første slutt er 5. Begge trenger skriveren i $5-4=1$ minutt. Flytter vi starten til 3, er hele intervallet $[3,5)$ opptatt av begge. Nå må den andre jobben vente i to minutter.
:::

::: {.reading-step title="Gå i dybden · Hva hvis jobbene tar ulik tid?"}
La den første jobben vare i $u$ minutter og den andre i $v$ minutter. Begge varighetene er positive. Med starttidene $a$ og $b$ trenger jobbene skriveren i intervallene $[a,a+u)$ og $[b,b+v)$. Hvis $b\ge a+u$, er første jobb ferdig før eller idet andre starter. Tilsvarende er andre ferdig i tide hvis $a\ge b+v$. I alle andre tilfeller ligger siste start før første slutt. Vi får altså overlapp akkurat når både $a<b+v$ og $b<a+u$.

Gå tilbake til avdelingene som sender jobber hvert åttende og hvert tjuende minutt. Prøv $u=3$ og $v=1$. La første avdeling begynne ved minutt 1 og den andre ved 4. Første jobb går fra 1 til 4. Andre avdeling får plass fra 4 til 5, og neste gang fra 24 til 25. Da er den ferdig akkurat når første avdeling vil starte ved 25. Neste gang den andre avdelingen vil bruke skriveren, er ved minutt 44. Da er jobben fra 41 ferdig. Dermed virker denne tidsplanen også over grensen mellom periodene.
:::
