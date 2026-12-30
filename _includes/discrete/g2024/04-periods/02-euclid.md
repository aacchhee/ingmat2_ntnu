### Når kommer vi tilbake?

Følg pekeren fra felt 1 med steg på 6 i et lager med 15 felt.

$$
1\to7\to13\to4\to10\to1
$$

Vi treffer felt 10 etter fire steg. Etter fem steg er vi tilbake ved start. Da har vi gått $5\cdot6=30$ felt, altså to hele runder. Hvorfor kan vi hoppe over felt 2 for alltid?

### To tall som forklarer turen

Et **primtall** har nøyaktig to positive divisorer. Vi kan skrive både 6 og 15 som produkter av primtall.

$$
6=2\cdot3,\qquad 15=3\cdot5.
$$

- **Største felles divisor** er det største positive tallet som deler begge tallene. Her er $\gcd(6,15)=3$. Både et steg og en hel runde flytter oss et multiplum av 3. Derfor kan vi aldri flytte oss akkurat ett felt fra start, selv etter mange runder.
- **Minste felles multiplum** er det minste positive tallet som er et multiplum av begge. Her er $\operatorname{lcm}(6,15)=30$. Det er den første avstanden som utgjør både et helt antall steg og et helt antall runder.

Del 30 på steglengden 6. Vi får perioden 5. Vi kan også dele antall felt på største felles divisor. For $n$ felt og steglengde $a$ er perioden

$$
\frac{n}{\gcd(n,a)}.
$$

Forutsi perioden med 15 felt og steg på 5. Kontroller i [figuren](#buffer). Prøv deretter 7.

### Finn største felles divisor for hånd

**Euklids algoritme** bruker divisjon med rest. Bytt ut tallparet med tallet du delte på og resten. Stopp når resten blir null.

$$
\begin{aligned}
26&=2\cdot10+6,\\
10&=1\cdot6+4,\\
6&=1\cdot4+2,\\
4&=2\cdot2+0.
\end{aligned}
$$

Siste rest ulik null er 2. Dermed er $\gcd(26,10)=2$. Hvorfor virker første bytte? Et tall som deler 26 og 10, deler også resten $26-2\cdot10$. Og et tall som deler 10 og 6, deler også $2\cdot10+6$. Vi beholder altså de samme felles divisorene.

Forutsi hvilke tall som står på andre linje i utskriften. I `a, b = b, r` regnes begge høyresidene ut før variablene endres. Prøv så med 15 og 6.

```{.pyodide-python}
#| label: discrete-periods-remainders
a, b = 26, 10
while b != 0:
    r = a % b
    print(a, "=", a // b, "*", b, "+", r)
    a, b = b, r
print("Største felles divisor", a)
```

::: {.reading-step title="Gå i dybden · Hvilke felt kan vi nå?"}
For positive heltall er $\gcd(n,a)\cdot\operatorname{lcm}(n,a)=na$. I primtallsfaktoriseringen bruker vi den minste eksponenten for hver primfaktor i divisoren og den største i multiplumet. Produktet får derfor med alle faktorene i $na$.

Sett $d=\gcd(n,a)$. Første retur kommer etter $\operatorname{lcm}(n,a)/a=n/d$ steg. Alle feltene før returen er ulike. En tidligere gjentakelse ville gitt en kortere runde. Siden alle feltene har samme rest som startfeltet ved divisjon med $d$, og det finnes akkurat $n/d$ slike felt, treffer vi alle sammen.
:::

### Divisjon med rest

Ved **divisjon med rest** skriver vi $a=nq+r$ med heltall $q,r$ og $0\le r<n$ for $n>0$. For eksempel er $19=15\cdot1+4$. Pekeren havner altså i felt 4. Å regne med slike rester kalles **modulær aritmetikk**. Når resten er null, sier vi at $n$ deler $a$ og skriver $n\mid a$.

### Regn med rester

Fra felt 13 går vi seks felt fram til 4 og deretter seks felt videre til 10. Vi får samme svar om vi tar begge stegene i ett regnestykke. Da er $13+2\cdot6=25$, som gir rest 10 ved divisjon med 15. Hvorfor kan vi trekke fra en hel runde underveis?

Vi kan også gange med rester. Ved divisjon med 15 gir $19\cdot17$ samme rest som $4\cdot2$. Bytt først ut 19 med 4. Hvor mange hele runder forsvinner fra produktet?

::: {.reading-step title="Gå i dybden · Hvorfor kommer vi tilbake?"}
Blant $n+1$ besøk i $n$ felt må to ha samme nummer. Hvis besøk $i$ og $j$ er like med $i<j$, er $(j-i)$ ganger steglengden delelig med $n$. Forklar hvorfor dette også gir en retur til start. Hvilken antakelse om steglengden brukte vi?
:::

::: {.reading-step title="Gå i dybden · Hva endrer startfeltet?"}
Vi har åtte felt og går seks fram. Fra 0 går vi til 6, deretter til $12\bmod 8=4$, så til $10\bmod 8=2$ og tilbake til 0.

Start i 1 i stedet. Nå får vi $1,7,5,3,1$. Seks er et partall, og vi trekker fra åtte ved hver passering. Et oddetall blir derfor alltid et oddetall.

Begge rundene tar $8/\gcd(8,6)=8/2=4$ steg. Starten bestemmer hvilke fire felt vi besøker. Endrer vi steget til 5, blir $\gcd(8,5)=1$ og perioden åtte.
:::
