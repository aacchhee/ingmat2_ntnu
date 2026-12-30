::: {.lesson-jumps}
[Tangenten](#tangent-line) · [Andre orden](#second-order) · [Flere ledd](#any-degree) · [Nøyaktighet](#accuracy)
:::

### Hvor lang blir siden?

I [kapittel 3](felles-03-extrema.qmd#zero-gradient) brukte vi stigningstallet til å finne mulige topper og bunner. Nå skal vi bruke det til å anslå hvor mye en lengde endrer seg.

En kvadratisk plate har areal $1\ \mathrm{m}^2$. Hver side er én meter. Vi vil lage en ny kvadratisk plate med **10 prosent større areal**. Hvor mye lengre må hver side bli?

Prøv med 10 cm ekstra. Arealet blir $1{,}10\cdot 1{,}10=1{,}21$ kvadratmeter. Det er for mye. Hva om vi prøver med halvparten?

```{.math-exercise}
#| label: felles-taylor-square-area
#| field-labels: Areal i kvadratmeter
En kvadratisk plate har sidelengde $1{,}05$ m. Finn arealet. Bruk punktum som desimaltegn i svarfeltet.
Arealet er _[441/400] $\mathrm{m}^2$.
```

Sammenlign arealet ditt med målet på $1{,}1\ \mathrm{m}^2$. Verkstedet godtar et avvik på én millimeter i **sidelengden**. For å avgjøre om 5 cm ekstra er godt nok, trenger vi et anslag for $\sqrt{1{,}1}$.

### Første orden · følg tangenten {#tangent-line}

La $x$ være arealet i kvadratmeter. Da er sidelengden i meter $f(x)=\sqrt{x}$. Vi starter ved $x_0=1$ fordi vi kjenner både lengden og stigningstallet der.

$$
f(1)=1,\qquad f'(x)=\frac{1}{2\sqrt{x}},\qquad f'(1)=\frac12.
$$

Stigningstallet forteller hvor raskt siden vokser når vi øker arealet litt. Regner vi med samme stigningstall gjennom hele økningen, får vi

$$
\text{ny lengde}\approx 1+\frac12\cdot(1{,}1-1)=1{,}05\ \mathrm{m}.
$$

Slik kan vi begrunne forslaget om 5 cm ekstra. Vi har fulgt **tangenten**, den rette linjen som går gjennom punktet på grafen og har samme stigningstall der.

#### Fra regnestykke til formel

Vi kaller $x_0$ for *utviklingspunktet* eller *arbeidspunktet*. Steget $h=x-x_0$ er positivt mot høyre og negativt mot venstre. Når $f$ er deriverbar i $x_0$, kan vi bruke tangenten til å *linearisere* funksjonen nær dette punktet.

$$
\underbrace{P_1(x)}_{\text{anslag}}
=\underbrace{f(x_0)}_{\text{startverdi}}
+\underbrace{f'(x_0)}_{\text{stigningstall}}\cdot
\underbrace{h}_{\text{steg}}.
$$

Prøv metoden på en mindre plate før du sjekker begge lengdene i Python.

```{.math-exercise}
#| label: felles-taylor-signed-step
#| field-labels: Steg fra utviklingspunktet, Sidelengde i meter
#| partial-credit: true
En kvadratisk plate har areal $x$ i kvadratmeter og sidelengde $\sqrt{x}$ i meter.
Vi reduserer arealet fra $x_0=1$ til $x=0{,}96$. Bruk punktum i svarene.
Finn steget med fortegn. $h=x-x_0=$ _[-1/25] $\mathrm{m}^2$
Hvilken sidelengde gir tangenten ved $x_0$? $1+h/2=$ _[49/50] m
```

**Hvor mange millimeter bommer vi?**

Koden regner ut kvadratroten og trekker fra anslaget. Vi ganger med 1000 for å gå fra meter til millimeter.

Stigningstallet til kvadratroten avtar når $x$ øker. Hvilket fortegn venter du på avviket?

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

Les av avviket ved `x = 1.1` og sammenlign med grensen på én millimeter. Bytt til `x = 0.96`. Steget skifter fortegn. Gjør avviket det samme?

### Andre orden · la grafen bøye av {#second-order}

Ved $x=1{,}1$ gir tangenten litt for stor lengde. Vi vil bøye grafen nedover uten å endre høyden eller stigningstallet i startpunktet. Det kan vi gjøre ved å legge til $ch^2$.

| Hva skjer med det nye leddet? | Uttrykk | Ved $h=0$ |
|:---|:---|:---|
| Selve leddet | $ch^2$ | $0$ |
| Førstederivert | $2ch$ | $0$ |
| Andrederivert | $2c$ | $2c$ |

De to første radene viser at vi beholder høyden og stigningstallet. I siste rad kan vi velge $2c=f''(x_0)$. Da får vi også samme andrederiverte som funksjonen.

$$
P_2(x)=P_1(x)+\frac{f''(x_0)}{2}h^2.
$$

For kvadratroten er $f'(x)=\tfrac12 x^{-1/2}$. Én derivasjon til gir $f''(x)=-\tfrac14 x^{-3/2}$. Ved $x_0=1$ er derfor $c=-1/8$. Vi bruker anslaget fra tangenten om igjen.

$$
\begin{aligned}
P_2(1{,}1)&=1{,}05-\frac{(0{,}1)^2}{8}\\
&=1{,}05-0{,}00125=1{,}04875.
\end{aligned}
$$

Nå har vi trukket fra $1{,}25$ mm. Sammenlign med avviket du fikk i Python. Er siden nå litt for lang eller litt for kort?

### Flere ledd · Taylorpolynomet {#any-degree}

Vi har bygd et *polynom* i $h$. Det er en endelig sum av tall ganger potenser som $1$, $h$, $h^2$ og $h^3$. I et **Taylorpolynom** velger vi tallene slik at de deriverte i startpunktet stemmer med dem til funksjonen.

- $P_0$ bruker bare startverdien $f(x_0)$.
- $P_1$ tar også med stigningstallet.
- $P_2$ tar i tillegg med den andrederiverte.

For å gå videre til $P_3$ trenger vi den tredjederiverte. Deriver $h^3$ tre ganger og følg tallene som kommer foran.

$$
h^3 \quad\longrightarrow\quad 3h^2
\quad\longrightarrow\quad 3\cdot2h
\quad\longrightarrow\quad 3\cdot2\cdot1.
$$

Produktet skrives $3!$ og leses «tre fakultet». Derfor deler vi den tredjederiverte på $3!$ når vi finner tallet foran $h^3$.

```{.math-exercise}
#| label: felles-taylor-cubic-coefficient
#| field-labels: Koeffisient foran tredje potens
Vi lager Taylorpolynomet av tredje orden til $f(x)=\sqrt{x}$ rundt $x_0=1$. Sett $h=x-1$.
Vi vet at $f^{(3)}(1)=3/8$. Hvilket tall skal stå foran $h^3$ i polynomet?
$c=$ _[1/16]
```

#### Én regel for alle ordener

På samme måte er $4!=4\cdot3\cdot2\cdot1=24$. Vi bruker også $1!=1$ og $0!=1$. Hvis $f$ har deriverte til og med orden $k$ i $x_0$, får vi

$$
P_k(x)=\sum_{j=0}^k \frac{f^{(j)}(x_0)}{j!}(x-x_0)^j.
$$

Les $\sum$ som «legg sammen». Start med $j=0$, der $f^{(0)}$ betyr $f$ og leddet er $f(x_0)$. Øk $j$ med én om gangen til og med $k$. Et ledd kan bli null. Derfor er graden *høyst* $k$.

#### Fra sum til løkke i Python

Hvordan kan vi få Python til å legge sammen leddene? Vi prøver med $f(x)=e^x$, som gir oss det samme uttrykket hver gang vi deriverer. Ved $x_0=0$ er alle verdiene lik 1. Et Taylorpolynom rundt null kalles også et *Maclaurinpolynom*.

$$
P_k(x)=\sum_{j=0}^k\frac{x^j}{j!},\qquad P_2(x)=1+x+\frac{x^2}{2}.
$$

```{.math-exercise}
#| label: felles-taylor-exp-second-order
#| field-labels: Anslag for eksponentialfunksjonen
Taylorpolynomet av andre orden til $e^x$ rundt null er $P_2(x)=1+x+x^2/2$.
Hvilket anslag gir det for $e^2$? $P_2(2)=$ _[5]
```

`range(k + 1)` gir heltallene fra 0 til og med `k`. Variabelen `anslag` tar vare på summen så langt. Finn igjen potensen og fakultetet i linjen som regner ut `ledd`.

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

Øk `k` fra 2 til 7. Hva skjer med feilen? Behold så `k = 7` og sett `x = 6`. Se på hvor mye det siste leddet endrer summen. Hvorfor kan vi trenge flere ledd når vi går lenger fra null?

### Hvor nøyaktig er anslaget? {#accuracy}

Gå tilbake til platen. Kan tredjegradsleddet gjøre avviket i sidelengden enda mindre?

```{.math-exercise}
#| label: felles-taylor-cubic-correction
#| field-labels: Endring i anslått sidelengde i millimeter
En kvadratisk plate har areal $x$ i kvadratmeter og sidelengde $\sqrt{x}$ i meter.
Vi går fra $x_0=1$ til $x=1{,}1$. Sett $h=x-1$.
Finn tredjegradsleddet i Taylorpolynomet til $f(x)=\sqrt{x}$ rundt $x_0=1$. Bruk $f^{(3)}(1)=3/8$.
Hvor mye endres anslaget når vi tar med dette leddet? Oppgi endringen med fortegn i millimeter.
$P_3(1{,}1)-P_2(1{,}1)$ svarer til _[1/16] mm.
```

Sammenlign anslagene i tabellen. Avvikene er avrundet.

| Orden | Anslag i meter | Riktig lengde minus anslag i mm |
|:--|--:|--:|
| 1 | 1,05 | $-1{,}1912$ |
| 2 | 1,04875 | $+0{,}0588$ |
| 3 | 1,0488125 | $-0{,}0037$ |

Her kommer vi innenfor én millimeter med andre orden. Nær utviklingspunktet gir flere ledd ofte et bedre anslag. Lenger unna kan feilen øke når vi tar med et ledd til.

Prøv den naturlige logaritmen for å se hva som kan skje når vi går langt fra utviklingspunktet.

```{.math-exercise}
#| label: felles-taylor-log-estimates
#| field-labels: Anslag av første orden, Anslag av andre orden
#| partial-credit: true
For $f(x)=\ln x$ rundt $x_0=1$ har vi $P_1(x)=x-1$ og $P_2(x)=(x-1)-(x-1)^2/2$.
Hva gir de to anslagene ved $x=3$?
$P_1(3)=$ _[2] og $P_2(3)=$ _[0]
```

Sammenlign avstanden fra hvert anslag til $\ln 3\approx1{,}099$. Hvilket anslag treffer best her?

::: {.reading-step title="Gå i dybden · Når gir tangenten et bedre anslag enn andre orden?"}

Vi følger de to anslagene for $\ln x$ fra utviklingspunktet $x_0=1$ ut til $x=3$. Siden $f'(x)=1/x$ og $f''(x)=-1/x^2$, får vi $f(1)=0$, $f'(1)=1$ og $f''(1)=-1$.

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

Andregradsleddet trekker anslaget ned på begge sider av punktet. Kan vi komme til å trekke fra for mye? Sammenlign grafene først nær 1 og så med `slutt = 3`.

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

Finn igjen anslagene ved $x=3$ i figuren. Hva skjer med avstanden til grafen for $\ln x$ når du følger kurvene tilbake mot $x=1$?
:::

::: {.reading-step title="Gå i dybden · Hva om vi fortsetter uten å stoppe?"}

Når vi fortsetter med alle leddene, får vi en *Taylorrekke*. Med startpunkt null kalles den en *Maclaurinrekke*. For $e^x$ kan vi komme så nær funksjonsverdien vi vil for hvert fast $x$ ved å ta med nok ledd. Andre rekker virker bare på et begrenset intervall.

For å se hvorfor avstanden fra null betyr noe, tar vi en rekke der forholdet mellom leddene er lett å se. I $1+x/2+x^2/4+x^3/8+\cdots$ ganger vi med $x/2$ for å få neste ledd. Dette er en geometrisk rekke. Når $-2<x<2$, er summen

$$
\frac{1}{1-x/2}=\frac{2}{2-x}.
$$

Ved $x=1$ får vi $1+1/2+1/4+\cdots$, som nærmer seg 2. Ved $x=3$ får vi derimot $1+1{,}5+2{,}25+\cdots$. Leddene blir større og større. Uansett hvor mange vi tar med, kan vi aldri komme nær funksjonsverdien $2/(2-3)=-2$.
:::

For å finne avvikene i tabellen måtte vi kjenne den riktige sidelengden. I [fane 4.2](#remainder) skal vi finne en grense for feilen **uten** å kjenne kvadratroten på forhånd.
