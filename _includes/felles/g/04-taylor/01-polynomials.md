::: {.lesson-jumps}
[Tangentlinjen](#tangent-line) · [Andre orden](#second-order) · [Flere ledd](#any-degree) · [Nøyaktighet](#accuracy)
:::

### Hvor lang blir siden?

En kvadratisk plate har areal $1\ \mathrm{m}^2$. Hver side er én meter. Vi vil lage en ny kvadratisk plate med **10 prosent større areal**. Hvor mye lengre må hver side bli?

Prøv med 10 cm ekstra. Arealet blir $1{,}10\cdot 1{,}10=1{,}21$ kvadratmeter. Det er for mye. Hva om vi prøver med halvparten?

```{.math-exercise}
#| label: felles-taylor-square-area
#| field-labels: Areal i kvadratmeter
Siden er nå $1{,}05$ m. Bruk punktum som desimaltegn i svarfeltet.
Arealet er _[441/400] $\mathrm{m}^2$.
```

Med 5 cm ekstra er vi bare $0{,}0025\ \mathrm{m}^2$ over målet. Den riktige sidelengden i meter er $\sqrt{1{,}1}$. Vi skal finne den så nøyaktig at vi kan si om 5 cm ekstra gir en feil på mer enn én millimeter.

**Etter denne uken** skal du kunne bygge et polynom ett ledd om gangen, sette en grense for feilen og bruke den samme metoden til å anslå høyden på en flate.

### Tangentlinjen gir det første anslaget {#tangent-line}

Vi måler arealet $x$ i kvadratmeter og sidelengden $f(x)=\sqrt{x}$ i meter. Vi starter ved $x_0=1$ fordi vi kjenner både lengden og stigningstallet der.

$$
f(1)=1,\qquad f'(x)=\frac{1}{2\sqrt{x}},\qquad f'(1)=\frac12.
$$

Stigningstallet forteller hvor raskt sidelengden vokser når vi øker arealet litt. Hvis vi regner med et fast stigningstall på $1/2$ gjennom hele økningen, blir endringen i lengde

$$
\frac12\cdot(1{,}1-1)=0{,}05.
$$

Der kom de 5 centimeterne fra! Vi har fulgt **tangenten**, den rette linjen som går gjennom punktet på grafen og har samme stigningstall der. For kvadratroten avtar stigningstallet når $x$ øker. Derfor gir tangenten litt for stor lengde.

Vi kaller tallet vi starter ved, $x_0$, for *utviklingspunktet*, også kalt *arbeidspunktet*. Steget er $h=x-x_0$. Det har fortegn.

```{.math-exercise}
#| label: felles-taylor-signed-step
#| field-labels: Steg fra utviklingspunktet, Sidelengde i meter
#| partial-credit: true
Vi reduserer arealet fra $1$ til $0{,}96$ kvadratmeter. Bruk punktum i svarene.
Hvor stort er steget? $h=$ _[-1/25]
Hvilken sidelengde gir tangenten? $1+h/2=$ _[49/50] m
```

For en funksjon $f$ som er deriverbar i $x_0$, gir samme regnemåte

$$
\underbrace{P_1(x)}_{\text{anslag}}
=\underbrace{f(x_0)}_{\text{startverdi}}
+\underbrace{f'(x_0)}_{\text{stigningstall}}\cdot
\underbrace{(x-x_0)}_{\text{steg}}.
$$

Å erstatte $f(x)$ med $P_1(x)$ nær $x_0$ kalles å *linearisere*.

Et *polynom* er en sum av et endelig antall ledd, der hvert ledd er et tall ganger en potens med heltallig eksponent fra null og oppover. For eksempel er $1+h/2$ et polynom i $h$. Vi gir anslagene våre navn etter hvor mange ganger vi har derivert.

- Bruker vi bare startverdien, har vi Taylorpolynomet av orden null, $P_0(x)=f(x_0)$.
- Tar vi også med stigningstallet, har vi Taylorpolynomet av første orden, $P_1(x)$.

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
**Hvor mange millimeter bommer vi?** Python kan regne ut kvadratroten direkte. Vi bruker det som en kontroll. Hvilket fortegn venter du når vi trekker anslaget fra den beregnede lengden?
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-taylor-side-length
from math import sqrt

x = 1.1
h = x - 1
p1 = 1 + h/2
avvik_mm = (sqrt(x) - p1)*1000
print("Anslag i meter:", p1)
print("Avvik i mm:", round(avvik_mm, 3))
```
:::
:::::

Avviket er omtrent $-1{,}191$ mm. Den nye siden blir altså over én millimeter for lang hvis vi bruker anslaget. Sett `x = 0.96`. Hvilket fortegn får selve steget nå? Undersøk om avviket også skifter fortegn.

### Andre orden tar med endringen i stigningstall {#second-order}

Vi vil bøye den rette linjen litt nedover. Legg til et ledd $ch^2$. I startpunktet er $h=0$, så både leddet og dets deriverte $2ch$ er null der. Vi beholder dermed både høyden og stigningstallet.

Den andrederiverte av $ch^2$ er $2c$. For å få samme andrederiverte som $f$ i startpunktet må vi velge $2c=f''(x_0)$. Dermed får vi

$$
P_2(x)=P_1(x)+\frac{f''(x_0)}{2}h^2,\qquad h=x-x_0.
$$

For kvadratroten er $f'(x)=\tfrac12 x^{-1/2}$. Én derivasjon til gir $f''(x)=-\tfrac14 x^{-3/2}$. Ved $x_0=1$ er derfor $c=-1/8$. Vi kan bruke det første anslaget om igjen.

$$
\begin{aligned}
P_2(1{,}1)&=1{,}05-\frac{(0{,}1)^2}{8}\\
&=1{,}05-0{,}00125=1{,}04875.
\end{aligned}
$$

Vi har trukket fra $1{,}25$ mm. Sammenlign med avviket fra koden. Nå er anslaget omtrent $0{,}059$ mm for kort.

#### Hva kan vi lese av en graf?

Prøv samme metode på den naturlige logaritmen $f(x)=\ln x$. Vi velger $x_0=1$ igjen. Da er $f(1)=0$, $f'(1)=1$ og $f''(1)=-1$ siden $f'(x)=1/x$ og $f''(x)=-1/x^2$. Det gir

$$
P_1(x)=x-1,\qquad P_2(x)=(x-1)-\frac{(x-1)^2}{2}.
$$

På hvilken side av grafen tror du tangenten ligger? Python skriver den naturlige logaritmen som `np.log`. Endre `bredde` fra `0.8` til `0.2` for å se nærmere på punktet $(1,0)$.

```{.pyodide-python}
#| label: felles-taylor-log-tangent
import numpy as np
import matplotlib.pyplot as plt

bredde = 0.8
x = np.linspace(1 - bredde, 1 + bredde, 201)
plt.plot(x, np.log(x), label="ln(x)")
plt.plot(x, x - 1, "--", label="Tangent")
plt.plot(1, 0, "ko")
plt.xlabel("x")
plt.ylabel("Funksjonsverdi")
plt.legend()
plt.show()
```

Tangenten ligger over grafen på begge sider av punktet. Vi tar med andregradsleddet, som trekker anslaget ned på begge sider. Kan vi komme til å trekke fra for mye?

```{.pyodide-python}
#| label: felles-taylor-log-quadratic
import numpy as np
import matplotlib.pyplot as plt

slutt = 1.5
x = np.linspace(0.5, slutt, 251)
h = x - 1
p1 = h
p2 = p1 - h**2/2
plt.plot(x, np.log(x), label="ln(x)")
plt.plot(x, p1, "--", label="Første orden")
plt.plot(x, p2, ":", label="Andre orden")
plt.xlabel("x")
plt.ylabel("Funksjonsverdi")
plt.legend()
plt.show()
```

Bytt til `slutt = 3`. Les av begge anslagene helt til høyre. Her er $P_1(3)=2$ og $P_2(3)=0$, mens $\ln 3\approx1{,}099$. Tangenten kommer nærmest! Et ekstra ledd hjelper ofte nær utviklingspunktet. Langt unna kan det gjøre anslaget dårligere.

### Hvordan legger vi til flere ledd? {#any-degree}

Når vi deriverer $h^3$ tre ganger, får vi $3h^2$, så $3\cdot 2h$ og til slutt $3\cdot 2\cdot 1=6$. Vi deler derfor den tredjederiverte på 6 for å få tallet foran $h^3$.

Produktet $3\cdot 2\cdot 1$ skrives $3!$ og leses «tre fakultet». På samme måte er $4!=4\cdot3\cdot2\cdot1=24$. Vi bruker også $1!=1$ og $0!=1$.

```{.math-exercise}
#| label: felles-taylor-cubic-coefficient
#| field-labels: Koeffisient foran tredje potens
For $f(x)=\sqrt{x}$ er $f^{(3)}(1)=3/8$. Hvilket tall skal stå foran $h^3$?
$c=$ _[1/16]
```

Nå har vi alle leddene til og med tredje orden. For $h=0{,}1$ får vi

$$
\begin{aligned}
P_3(1+h)&=1+\frac{h}{2}-\frac{h^2}{8}+\frac{h^3}{16},\\
P_3(1{,}1)&=1{,}04875+0{,}0000625=1{,}0488125.
\end{aligned}
$$

**Den generelle regelen.** Hvis $f$ har deriverte til og med orden $k$ i $x_0$, får vi *Taylorpolynomet av orden $k$* ved å fortsette mønsteret.

$$
P_k(x)=\sum_{j=0}^k \frac{f^{(j)}(x_0)}{j!}(x-x_0)^j.
$$

Les $\sum$ som «legg sammen». Start med $j=0$, der $f^{(0)}$ betyr $f$ og leddet er $f(x_0)$. Øk $j$ med én om gangen til og med $k$. Polynomet og funksjonen har nå samme verdi og samme deriverte opp til orden $k$ i startpunktet. Et ledd kan bli null. Graden er derfor *høyst* $k$.

#### En sum i Python

For $f(x)=e^x$ får vi $e^x$ hver gang vi deriverer. Ved $x_0=0$ er alle verdiene lik 1. Et Taylorpolynom rundt null kalles også et *Maclaurinpolynom*.

$$
P_k(x)=\sum_{j=0}^k\frac{x^j}{j!},\qquad P_2(x)=1+x+\frac{x^2}{2}.
$$

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
Regn ut $P_2(2)$ før du kjører koden. I Python gir `range(k + 1)` heltallene fra 0 til og med `k`. Variabelen `anslag` tar vare på summen så langt.
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-taylor-exp-sum
from math import exp, factorial

x = 2
k = 2
anslag = 0
for j in range(k + 1):
    ledd = x**j / factorial(j)
    anslag = anslag + ledd
    print("Orden", j, "gir", anslag)
print("Absolutt feil:", abs(exp(x) - anslag))
```
:::
:::::

Med $k=2$ får vi 5, mens $e^2$ er omtrent $7{,}389$. Øk `k` til 7 og se hva feilen blir. Behold så `k = 7` og sett `x = 6`. Hvorfor kan de første sju leddene etter konstantleddet være for få nå? Se spesielt på hvor mye det siste leddet endrer summen.

#### Hva om vi fortsetter uten å stoppe?

Når vi fortsetter med alle leddene, får vi en *Taylorrekke*. Med startpunkt null kalles den en *Maclaurinrekke*. For $e^x$ kan vi komme så nær funksjonsverdien vi vil for hvert fast $x$ ved å ta med nok ledd. Andre rekker virker bare på et begrenset intervall.

Se på rekken $1+x/2+x^2/4+x^3/8+\cdots$. Vi ganger med $x/2$ for å få neste ledd. Dette er en geometrisk rekke. Når $-2<x<2$, er summen

$$
\frac{1}{1-x/2}=\frac{2}{2-x}.
$$

Ved $x=1$ får vi $1+1/2+1/4+\cdots$, som nærmer seg 2. Ved $x=3$ får vi derimot $1+1{,}5+2{,}25+\cdots$. Leddene blir større og større. Uansett hvor mange vi tar med, kan vi aldri komme nær funksjonsverdien $2/(2-3)=-2$.

### Hvor nøyaktig er anslaget? {#accuracy}

For platen kan vi oppsummere det vi har funnet med én rad for hvert nytt ledd. Fortegnet viser om vi må legge til eller trekke fra noe for å få riktig lengde.

| Orden | Anslag i meter | Riktig lengde minus anslag i mm |
|:--|--:|--:|
| 1 | 1,05 | $-1{,}1912$ |
| 2 | 1,04875 | $+0{,}0588$ |
| 3 | 1,0488125 | $-0{,}0037$ |

Her har vi brukt en kalkulator for å finne avvikene. Kan vi garantere at vi er innenfor én millimeter **uten** å kjenne kvadratroten på forhånd? Det er oppgaven til [restleddet](#remainder).
