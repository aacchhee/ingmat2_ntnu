### Hvilken faktor låser mønsteret?

Et primtall har nøyaktig to positive divisorer. Ved **primtallsfaktorisering** skriver vi for eksempel $6=2\cdot3$ og $15=3\cdot5$. Største felles divisor, $\gcd(6,15)=3$, får vi ved å ta laveste eksponent for hvert primtall. Høyeste eksponent gir minste felles multiplum, $\operatorname{lcm}(6,15)=30$. For positive $a,b$ er produktet av disse to størrelsene $ab$.

**Euklids algoritme** finner største felles divisor uten faktorisering. En felles divisor av $a,b$ deler også $a-qb$. En divisor av $b$ og resten deler omvendt $a$. Bytt derfor ut paret med divisoren og resten til resten er null.

$$
15=2\cdot6+3,\qquad 6=2\cdot3+0.
$$

Siste rest ulik null er 3. Les første linje baklengs. Vi får $3=15-2\cdot6$.

### Når treffer vi felt 10?

Vi må løse $1+6k\equiv10\pmod{15}$, altså $6k\equiv9\pmod{15}$. Det er det samme som $6k+15y=9$ for et heltall $y$. Gang uttrykket for 3 med 3. Vi får $9=3\cdot15-6\cdot6$. Dermed er $k=-6$ en løsning. Legger vi til 5, øker $6k$ med 30 og resten står fast. Første ikke-negative løsning blir $-6+2\cdot5=4$. Kontroller i figuren.

Hvorfor akkurat 5? For retur må $15\mid6k$. Del **også modulen** på 3. Nå må $5\mid2k$. Siden 2 og 5 ikke har felles primfaktor, må $5\mid k$. Første positive retur er etter fem steg. For $n$ felt og steg $a$ gir samme argument perioden $n/\gcd(a,n)$. Fra start $s$ kan vi nå akkurat feltene $t$ der $\gcd(a,n)\mid(t-s)$.

### Utvidet Euklid for hånd

For en lengre utregning lagrer vi alle restene. Med 26 og 10 får vi

$$
\begin{aligned}
26&=2\cdot10+6,\\
10&=1\cdot6+4,\\
6&=1\cdot4+2,\quad 4=2\cdot2.
\end{aligned}
$$

Sett inn baklengs fra siste rest ulik null.

$$
\begin{aligned}
2&=6-4=2\cdot6-10\\
 &=2(26-2\cdot10)-10\\
 &=2\cdot26-5\cdot10.
\end{aligned}
$$

Dette er **Bézouts identitet** i et eksempel. Generelt finnes heltall $u,v$ slik at $au+bv=d$ med $d=\gcd(a,b)$ for positive $a,b$.

Forutsi restene. I `a, b = b, r` regnes begge høyresidene ut før variablene endres. Bytt til 35 og 22. Skriv Bézout-koeffisientene for hånd og sjekk dem med multiplikasjon.

```{.pyodide-python}
#| label: discrete-periods-remainders
a, b = 26, 10
while b != 0:
    r = a % b
    print(a, "=", a // b, "*", b, "+", r)
    a, b = b, r
print("Største felles divisor", a)
```

### Fra én løsning til alle

En lineær **diofantisk ligning** $ax+by=c$ spør etter heltall. Hver venstreside er delelig med $d$. Hvis $d\mid c$, kan vi gange Bézouts identitet med $c/d$ og få en løsning $(x_0,y_0)$. Dermed er kravet både nødvendig og tilstrekkelig. Alle løsninger er gitt ved

$$
x=x_0+(b/d)t,\quad y=y_0-(a/d)t
$$

for $t\in\mathbb Z$. Tilsvarende har $ax\equiv c\pmod b$ løsning akkurat når $d\mid c$. Alle $x$ har da samme rest modulo $b/d$.

::: {.reading-step title="Gå i dybden · Hvorfor mangler ingen løsninger?"}
Trekk to løsninger fra hverandre og del på $d$. Da er $(a/d)(x-x_0)=-(b/d)(y-y_0)$. Siden de reduserte koeffisientene er relativt primiske, må $b/d$ dele $x-x_0$. Sett inn $x-x_0=(b/d)t$ og finn $y-y_0$. Bruk så $26x+10y=14$ til å undersøke om begge tall kan være positive.
:::
