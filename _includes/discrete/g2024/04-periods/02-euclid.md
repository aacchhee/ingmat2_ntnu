### Hvorfor kommer vi aldri til felt 2?

I et minne med 15 felt fra 0 til 14 skriver vi først i felt 1. Etter hver skriving går vi seks felt fram, og etter 14 kommer 0. Turen ser slik ut.

$$
1\to7\to13\to4\to10\to1
$$

Se på numrene vi besøker. Deler du hvert av dem på 3, får du rest 1. Det har en enkel grunn. Vi legger til 6 for hvert steg og trekker fra 15 når vi passerer slutten. Begge tallene er delelige med 3. Ingen av disse regneoperasjonene endrer derfor resten ved divisjon med 3. Felt 2 har rest 2, så det vil alltid være utenfor rekkevidde.

Vi brukte en lignende idé da vi viste at [noen filformater var umulige å nå](discrete-03-proof.qmd#transitions). Finn en egenskap som alle steg bevarer, og sjekk om målet har den.

### To tall som forklarer turen

Et positivt heltall som går opp i et tall uten rest, kalles en **divisor**. Et **primtall** er et heltall større enn 1 med akkurat to positive divisorer, 1 og seg selv. Vi kan skrive både steglengden og antallet felt som produkter av primtall.

$$
6=2\cdot3,\qquad 15=3\cdot5.
$$

**Største felles divisor** er det største positive heltallet som deler begge tallene. Her er det 3. Vi skriver $\gcd(6,15)=3$. Forkortelsen kommer fra *greatest common divisor*.

Når er vi først tilbake? Vi må ha gått både et helt antall steg og et helt antall runder. Avstanden må derfor være et **multiplum** av både 6 og 15. Med andre ord må den stå i både seksergangen og femtengangen.

- Etter hele steg har vi gått 6, 12, 18, 24, 30, …
- Etter hele runder har vi gått 15, 30, 45, …

Det første felles tallet er 30. Dette er **minste felles multiplum**, det minste positive tallet som er delelig med både 6 og 15. Vi skriver $\operatorname{lcm}(6,15)=30$, fra *least common multiple*. Deler vi 30 på 6, får vi fem steg. Deler vi på 15, får vi to runder.

Antall steg til første retur kalles **perioden**. Vi finner den ved å dele den første felles avstanden på steglengden. Det går også an å dele antall felt på største felles divisor. La $n$ være antall felt og $a$ fast steglengde, begge positive heltall.

$$
\text{Antall steg til første retur}
=\frac{\operatorname{lcm}(n,a)}{a}
=\frac{n}{\gcd(n,a)}.
$$

Med 15 felt og steg på 6 får vi $15/3=5$. Hvilken periode venter du med steg på 5? Prøv deretter 7 og sjekk i [figuren](#buffer).

::: {.reading-step title="Gå i dybden · Hvor kommer den siste brøken fra?"}
Prøv med 12 og 18. Vi har $12=2^2\cdot3$ og $18=2\cdot3^2$. For en felles divisor må vi holde oss til faktorene som begge har. Vi får høyst én 2-er og én 3-er, så største felles divisor er $2\cdot3=6$.

Et felles multiplum må få med alt som trengs for å være delelig med hvert tall. Da trenger vi minst to 2-ere og to 3-ere. Minste felles multiplum er $2^2\cdot3^2=36$.

Ganger vi 6 og 36, får vi akkurat de samme primfaktorene som i $12\cdot18$. For hver primfaktor tok vi den minste eksponenten i divisoren og den største i multiplumet. Til sammen får vi dermed begge eksponentene med. Det gir for alle positive heltall

$$
\gcd(n,a)\cdot\operatorname{lcm}(n,a)=na.
$$

Del begge sider på $a\cdot\gcd(n,a)$. Da står de to uttrykkene for perioden igjen.
:::

### Euklids algoritme for hånd

La oss prøve et større minne med 26 felt og steg på 10. Vi trenger største felles divisor for å finne perioden, men vi kan slippe å skrive tallene som produkter av primtall. Del 26 på 10. Vi får 2 med rest 6. I neste linje deler vi 10 på denne resten. Fortsett på samme måte til resten blir 0.

$$
\begin{aligned}
26&=2\cdot10+6,\\
10&=1\cdot6+4,\\
6&=1\cdot4+2,\\
4&=2\cdot2+0.
\end{aligned}
$$

På siste linje deler vi på 2 og får rest 0. Da er $\gcd(26,10)=2$, så pekeren kommer tilbake etter $26/2=13$ steg. Dette er **Euklids algoritme**. Hver ny rest er mindre enn tallet vi delte på, så vi må til slutt få rest 0.

Hvorfor kan vi gå fra 26 og 10 til 10 og 6? Ethvert tall som deler 26 og 10, deler også $26-2\cdot10=6$. Og ethvert tall som deler 10 og 6, deler $2\cdot10+6=26$. Vi beholder akkurat de samme felles divisorene ved hvert bytte.

I koden er `a` og `b` de to tallene i hver divisjon. Her gir `%` resten og `//` heltallskvotienten. I `a, b = b, r` bruker Python de gamle verdiene på høyre side før tilordningen. Hva står på den andre linjen i utskriften? Kjør koden og prøv så 15 og 6.

```{.pyodide-python}
#| label: discrete-periods-remainders
a, b = 26, 10
while b != 0:
    r = a % b
    print(a, "=", a // b, "*", b, "+", r)
    a, b = b, r
print("Største felles divisor", a)
```

::: {.reading-step title="Gå i dybden · Treffer vi alle feltene som har riktig rest?"}
Gå tilbake til et minne med $n$ felt og steg på $a$. Kall største felles divisor for $d$, altså $d=\gcd(n,a)$. Vi beholder resten ved divisjon med $d$ fordi både $a$ og $n$ er delelige med $d$. Av de $n$ feltene har akkurat $n/d$ samme rest som startfeltet. Med 15 felt, steg på 6 og start i 1 er det feltene 1, 4, 7, 10 og 13.

Kan et felt dukke opp to ganger før vi er tilbake ved start? Anta at vi er på samme felt etter $i$ og $j$ steg, med $i<j$. Da utgjør $(j-i)a$ et helt antall runder. Tar vi $j-i$ steg fra start, kommer vi derfor tilbake dit også. Dette ville gitt en tidligere retur enn den første, så en slik gjentakelse er umulig.

Vi ser altså $n/d$ ulike felt før vi kommer tilbake. Det er akkurat så mange som har riktig rest. Dermed må vi treffe alle sammen.

Dette forklarer også hvorfor en retur må komme når steglengden er fast. Blant $n+1$ besøk i $n$ felt må minst ett felt gå igjen. Antall steg mellom de to besøkene ville tatt oss fra start tilbake til start.
:::

::: {.reading-step title="Gå i dybden · Hva endrer startfeltet?"}
Med åtte felt og steg på seks gir start i 0 turen $0,6,4,2,0$. Flytter vi starten til 1, får vi $1,7,5,3,1$. Både steglengden og antall felt er partall. Derfor blir vi på partall i den første turen og på oddetall i den andre.

Begge turene tar $8/\gcd(8,6)=4$ steg. Starten avgjør hvilke fire felt vi besøker. Endrer vi steget til 5, er $\gcd(8,5)=1$. Nå bruker vi alle åtte feltene uansett hvor vi starter.
:::

### Når kan vi regne med resten underveis?

Tenk deg igjen ringen med 15 felt og steg på 6. Fra felt 13 går vi seks felt fram til 4 og derfra seks videre til 10. Skriver vi $\bmod 15$ for resten når vi deler på 15, kan vi også ta begge steg i ett regnestykke. Da får vi $(13+2\cdot6)\bmod 15=10$. Vi kan trekke fra en hel runde når som helst i summen.

Det går også an å gange med rester. Bytt ut 19 med 4 i $19\cdot17$. Da fjerner vi $15\cdot17$, altså 17 hele runder. Bytter vi så ut 17 med 2 i $4\cdot17$, fjerner vi $4\cdot15$ til. Resten blir $4\cdot2=8$. Prøv å kontrollere det ved å dele det opprinnelige produktet på 15.
