::: {.lesson-jumps}
[Restledd](#taylor-error) · [Feilgrenser](#error-bounds) · [Sinus](#sine-accuracy) · [Middelverdisetningen](#mean-value-theorem)
:::

### Restleddet · hvor mye mangler? {#taylor-error}

Verkstedet godtar et avvik på én millimeter i sidelengden. For platen i [fane 4.1](#accuracy) ga tangenten $1{,}05$ m. Vi kan skrive en nøyaktig likhet hvis vi setter av plass til det som mangler.

$$
\sqrt{1{,}1}=1{,}05+R_2(1{,}1).
$$

Tallet vi må legge til, kalles **restleddet**. Det kan være negativt. Her er $1{,}05^2>1{,}1$, så anslaget er for høyt og restleddet negativt.

Når vi skal avgjøre om siden er innenfor toleransen, trenger vi størrelsen på avviket. Den kaller vi **absolutt feil**. Vi bruker nummeret på den neste deriverte som indeks på $R$.

| Anslag | Restledd med fortegn | Absolutt feil |
|:---|:---|:---|
| $P_1$ | $R_2=f-P_1$ | $\lvert R_2\rvert$ |
| $P_2$ | $R_3=f-P_2$ | $\lvert R_3\rvert$ |
| $P_3$ | $R_4=f-P_3$ | $\lvert R_4\rvert$ |

```{.math-exercise}
#| label: felles-taylor-signed-remainder
#| field-labels: Restledd, Absolutt feil
#| partial-credit: true
Vi måler en lengde til $12$ mm. Et Taylorpolynom av andre orden gir anslaget $12{,}3$ mm.
Bruk målingen som riktig verdi. Finn først restleddet (måling minus anslag), så den absolutte feilen.
$R_3=$ _[-3/10] mm
$\lvert R_3\rvert=$ _[3/10] mm
```

### Feilgrenser · hvor mye kan vi bomme? {#error-bounds}

Vi vet sjelden hva den riktige verdien er. Da hjelper det å vite hvor stor feilen **høyst** kan bli. Vi begynner med tangenten og går deretter videre til andre orden.

#### Første orden på platen

La $h=x-x_0$ være steget fra utviklingspunktet. Hvis $f$ har kontinuerlig andrederivert mellom $x_0$ og $x$, med endepunktene medregnet, gir **Taylors teorem** for $x\ne x_0$

$$
f(x)=\underbrace{f(x_0)+f'(x_0)h}_{P_1(x)}
+\underbrace{\frac{f''(a)}{2}h^2}_{R_2(x)}.
$$

Tallet $a$ ligger strengt mellom $x_0$ og $x$. Når vi regner ut $P_2$, bruker vi $f''(x_0)$ i startpunktet. I restleddet $R_2$ står det derimot $f''(a)$ i et **ukjent punkt underveis**.

Vi klarer oss uten å finne $a$. For kvadratroten er $f''(t)=-1/(4t^{3/2})$. Vi går fram i tre trinn.

1. **Finn intervallet.** Vi går fra $1$ til $1{,}1$. Steget er $h=0{,}1$.
2. **Finn en grense $M$ for $\lvert f''(t)\rvert$.** Nevneren i $1/(4t^{3/2})$ vokser. Brøken er derfor størst ved $t=1$. Vi kan bruke $M=1/4$.
3. **Sett inn $M$ og steget.** Feilgrensen i meter blir

$$
\lvert R_2(1{,}1)\rvert\le\frac{M}{2}h^2
=\frac{1/4}{2}\cdot(0{,}1)^2
=0{,}00125.
$$

Feilen er høyst $1{,}25$ mm. Denne grensen er for stor til at vi kan garantere én millimeters nøyaktighet. Hva om vi kunne ta et kortere steg?

```{.math-exercise}
#| label: felles-taylor-halved-bound
#| field-labels: Faktor for feilgrensen
Vi anslår en funksjonsverdi med tangenten. Feilgrensen er $Mh^2/2$, der $h$ er steget og $M>0$ er en øvre grense for $\lvert f''(t)\rvert$ på hele intervallet.
Halver et steg $h>0$ og behold samme $M$. Hvilken brøkdel av den gamle feilgrensen får du?
Ny grense delt på gammel grense er _[1/4].
```

I [ukesoppgaven om sykkelveien](#bike-error) bruker du den samme ideen den andre veien. Du kjenner toleransen i millimeter og skal finne hvor langt du kan gå før avviket blir for stort.

#### Fra første til andre orden

For platen er både startarealet og det nye arealet gitt. Vi beholder derfor steget og tar med ett ledd til. Etter $P_2$ trenger vi $R_3$. Da bytter vi fra andrederivert til tredjederivert, fra $2!$ til $3!$ og fra $h^2$ til $h^3$.

$$
R_3(x)=\frac{f^{(3)}(a)}{3!}h^3.
$$

For kvadratroten er $f^{(3)}(t)=3/(8t^{5/2})$. Igjen er brøken størst ved $t=1$. Den er positiv på hele intervallet, og nå får vi

$$
0<R_3(1{,}1)\le\frac{3/8}{6}(0{,}1)^3=0{,}0000625.
$$

Feilen er høyst $0{,}0625$ mm. **Andre orden holder** for toleransen på én millimeter. Fortegnet forteller oss også at anslaget $P_2(1{,}1)=1{,}04875$ m er litt for lavt.

**Sammenlign grensen med den faktiske feilen.**

Hvilket tall tror du er størst, den absolutte feilen eller feilgrensen? Kontroller først for $h=0{,}1$.

Bytt så til `h = -0.1`. I koden velger `min` det minste av de to endepunktene. Hvorfor trenger vi det?

```{.pyodide-python}
#| label: felles-taylor-bound-vs-error
from math import sqrt

h = 0.1
t = min(1, 1 + h)
M = 3/(8*t**2.5)
grense = M*abs(h)**3/6
p2 = 1 + h/2 - h**2/8
feil = abs(sqrt(1 + h) - p2)
print("M:", M)
print("Grense i mm:", 1000*grense)
print("Feil i mm:", 1000*feil)
```

Stegene er like lange. Sammenlign verdiene av $M$ for å forklare hvorfor grensen likevel endrer seg.

#### Taylors teorem for alle ordener

Mønsteret er det samme hver gang. Etter et polynom av orden $k-1$ bruker vi den deriverte av orden $k$. Anta at $k\ge 1$ er et heltall, og at $f$ har kontinuerlige deriverte til og med orden $k$ på hele intervallet fra $x_0$ til $x$. For $x\ne x_0$ finnes det et tall $a$ strengt mellom dem slik at

$$
f(x)=P_{k-1}(x)+R_k(x),\qquad
R_k(x)=\frac{f^{(k)}(a)}{k!}h^k.
$$

Dette kalles *restleddet på Lagranges form*. I selve utviklingspunktet er restleddet null. Hvis $\lvert f^{(k)}(t)\rvert\le M$ på **hele** intervallet, har vi feilgrensen

$$
\lvert R_k(x)\rvert\le \frac{M}{k!}\lvert h\rvert^k.
$$

### Eksempel · sinus med fire desimaler {#sine-accuracy}

For platen målte vi feilen i millimeter. Når vi skal runde av et tall, kan vi bruke feilgrensen til å sjekke om alle mulige verdier rundes av likt.

Vi prøver med $\sin(1)$, der vinkelen er målt i **radianer**. Deriver $\sin x$ én gang om gangen og sett inn $x_0=0$.

| Orden | Funksjon eller derivert | Verdi i 0 |
|:---|:---|---:|
| 0 | $\sin x$ | 0 |
| 1 | $\cos x$ | 1 |
| 2 | $-\sin x$ | 0 |
| 3 | $-\cos x$ | $-1$ |
| 4 | $\sin x$ | 0 |

Mønsteret starter på nytt hver fjerde gang. Alle ledd med partallseksponent forsvinner. Dermed er $P_2(x)=P_1(x)=x$. Det er grunnen til at vi ofte bruker $\sin x\approx x$ for små vinkler.

For å få flere riktige desimaler prøver vi fire ledd med oddetallseksponent.

$$
P_8(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}.
$$

Ved $x=1$ får vi $P_8(1)\approx0{,}8414682540$. Alle de deriverte til sinus er høyst 1 i absoluttverdi. Med $k=9$ og $M=1$ kan vi derfor bruke grensen $1/9!<0{,}00000276$.

Selv om vi trekker grensen fra eller legger den til anslaget, blir vi mellom $0{,}84145$ og $0{,}84155$. Alle tallene i dette åpne intervallet avrundes til **0,8415**. Derfor holder fire ledd.

### Middelverdisetningen · hvorfor finnes det et punkt underveis? {#mean-value-theorem}

Vi har brukt et ukjent punkt $a$ i hvert restledd. Ideen er lettest å se hvis vi bare kjenner startverdien $P_0$. Da er restleddet hele endringen.

Tenk på en vogn som kjører framover. Vi finner endringen i posisjon ved å gange gjennomsnittsfarten med tiden som har gått. Har vognen akkurat denne farten på noe tidspunkt?

Vognen har posisjon $f(t)=t^2$ meter etter $t$ sekunder. Fra $t=1$ til $t=3$ går den fra 1 til 9 meter. Linjen gjennom disse to punktene på grafen kalles en *sekant*. Stigningstallet er gjennomsnittsfarten i meter per sekund.

$$
\frac{f(3)-f(1)}{3-1}=\frac{9-1}{2}=4.
$$

På et bestemt tidspunkt er farten stigningstallet til tangenten. Når speedometeret viser gjennomsnittsfarten, er tangenten derfor parallell med sekanten.

```{.math-exercise}
#| label: felles-taylor-parallel-time
#| field-labels: Tid i sekunder
En vogn har posisjon $f(t)=t^2$ meter og fart $f'(t)=2t$ m/s etter $t$ sekunder.
Fra $t=1$ til $t=3$ er gjennomsnittsfarten $4$ m/s. Når i dette intervallet viser speedometeret akkurat gjennomsnittsfarten?
$t=$ _[2] sekunder
```

For et sluttidspunkt $b>1$ er stigningstallet til sekanten $m=(b^2-1)/(b-1)$. Vi finner tidspunktet $a$ ved å løse $2a=m$. Hvilken av de to rette linjene ligger øverst i figuren?

```{.pyodide-python}
#| label: felles-taylor-mean-value
import numpy as np
import matplotlib.pyplot as plt

b = 3
m = (b**2 - 1)/(b - 1)
a = m/2
t = np.linspace(1, b, 101)
plt.plot(t, t**2, label="Posisjon")
plt.plot(t, 1 + m*(t - 1), "--", label="Sekant")
plt.plot(t, a**2 + m*(t - a), ":", label="Tangent")
plt.plot(a, a**2, "ko")
plt.xlabel("Tid (s)")
plt.ylabel("Posisjon (m)")
plt.legend()
plt.show()
print("Tid i sekunder:", a)
```

Endre `b` til 5. Sammenlign avstanden fra $a$ til hvert av endepunktene. For denne parabelen ligger $a$ alltid midt i intervallet. Gjelder det også hvis farten øker på en annen måte?

```{.math-exercise}
#| label: felles-taylor-cubic-speed
#| field-labels: Gjennomsnittsfart i meter per sekund, Fart i midten av tidsintervallet i meter per sekund
#| partial-credit: true
En vogn har posisjon $f(t)=t^3$ meter etter $t$ sekunder.
Finn gjennomsnittsfarten fra $t=1$ til $t=3$ og farten midt i tidsintervallet.
Gjennomsnittsfarten er _[13] m/s.
$f'(2)=$ _[12] m/s
```

Sammenlign de to fartene. Når tror du vognen har akkurat gjennomsnittsfarten, før eller etter $t=2$? Begrunn svaret ut fra hvordan farten endrer seg.

**Middelverdisetningen** gir oss minst ett punkt der tangenten er parallell med sekanten. Den gjelder når $f$ er kontinuerlig på det lukkede intervallet mellom $x_0$ og $x$ og deriverbar i det indre. For $x\ne x_0$ finnes det da et tall $a$ strengt mellom endepunktene slik at

$$
f'(a)=\frac{f(x)-f(x_0)}{x-x_0}.
$$

Gang med steget $h=x-x_0$. Da ser vi igjen Taylors teorem med $k=1$.

$$
f(x)=\underbrace{f(x_0)}_{P_0(x)}+\underbrace{f'(a)h}_{R_1(x)}.
$$

::: {#cauchy-mean-value .reading-step title="Gå i dybden · Hvordan får vi restleddet for alle ordener?"}

**Beviset er ikke pensum.** For å gå fra $k=1$ til høyere ordener vil vi sammenligne restleddet med potensen $h^k$. Da trenger vi en variant av middelverdisetningen der begge størrelsene kan variere.

Cauchys middelverdisetning sammenligner endringene i to funksjoner $u$ og $v$. Anta at begge er kontinuerlige på det lukkede intervallet mellom $x_0$ og $x$ og deriverbare i det indre, og at $v'$ aldri er null der. For $x\ne x_0$ finnes et tall $a$ strengt mellom endepunktene slik at

$$
\frac{u(x)-u(x_0)}{v(x)-v(x_0)}=\frac{u'(a)}{v'(a)}.
$$

Vi velger $u(t)=f(t)-P_{k-1}(t)$ og $v(t)=(t-x_0)^k/k!$. Begge er null i $x_0$. Det samme gjelder hver av de deriverte opp til og med orden $k-1$. Første gang får vi derfor

$$
\frac{u(x)}{v(x)}=\frac{u'(a_1)}{v'(a_1)}.
$$

Hvis $k\ge2$, kan vi bruke setningen igjen, nå på $u'$ og $v'$ mellom $x_0$ og $a_1$. Da får vi $u''(a_2)/v''(a_2)$. Vi kan fortsette til orden $k$ fordi alle de aktuelle deriverte av $v$ er forskjellige fra null i det indre av intervallene.

Etter $k$ derivasjoner er $P_{k-1}$ blitt null og $v$ blitt 1. Den siste brøken er derfor $f^{(k)}(a_k)$. Gang med $v(x)$, så har vi formelen for $R_k(x)$ med $a=a_k$.
:::

Så langt har vi tatt ett steg langs en tallinje. I [fane 4.3](#several-variables) skal vi anslå høyden på en flate når vi tar et steg i hver av to retninger.
