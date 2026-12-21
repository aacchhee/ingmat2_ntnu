::: {.lesson-jumps}
[Sykkelveien](#bike-error) · [Restleddet](#taylor-error) · [Middelverdisetningen](#mean-value-theorem) · [Feilgrenser](#error-bounds) · [Sinus](#sine-accuracy) · [Fordypning](#cauchy-mean-value)
:::

### Hvor mye må vi legge til? {#taylor-error}

For å finne sidelengden til platen i [fane 4.1](#polynomials) brukte vi først tangenten. Den ga $1{,}05$ m. Vi kan skrive en nøyaktig likhet så snart vi setter av plass til det som mangler.

$$
\sqrt{1{,}1}=1{,}05+R_2(1{,}1).
$$

Tallet vi må legge til, kalles **restleddet**. Det kan være negativt. Vi vet for eksempel at $1{,}05^2>1{,}1$, så her må vi ned litt.

Vi bruker nummeret på den neste deriverte som indeks på $R$. Etter $P_1$ kommer $R_2$, og etter $P_2$ kommer $R_3$.

| Når vi bruker | Restledd med fortegn | Absolutt feil |
|:---|:---|:---|
| $P_1$ | $R_2=f-P_1$ | $\lvert R_2\rvert$ |
| $P_2$ | $R_3=f-P_2$ | $\lvert R_3\rvert$ |
| $P_3$ | $R_4=f-P_3$ | $\lvert R_4\rvert$ |

```{.math-exercise}
#| label: felles-taylor-signed-remainder
#| field-labels: Restledd, Absolutt feil
#| partial-credit: true
En måling gir $12$ mm. Et polynom av andre orden gir $12{,}3$ mm. Bruk målingen som riktig verdi.
$R_3=$ _[-3/10] mm
$\lvert R_3\rvert=$ _[3/10] mm
```

#### Ukesoppgave · Sykkelveien {#bike-error}

**Hvor langt holder en rett linje?**

Bunnen i modellen fra uke 3 ligger 1000 mm over referansenivået. Der er stigningen null, så tangenten er vannrett. Vi stiller inn en vannrett laserstråle 1000 mm høyere, altså 2000 mm over referansenivået. Hvor langt kan du gå fra bunnen før avstanden opp til strålen ifølge modellen blir mindre enn 999 mm?

La $s$ være avstanden i meter fra bunnen mot høyre. Modellen gir høyden $1000+5s^2$ mm. Hvordan henger restleddet sammen med avstanden opp til laserstrålen? Prøv å finne grensen for $s$ på papir først.

```{.pyodide-python}
#| label: felles-taylor-bike-error
#| task: "En laser ligger 2000 mm over referansenivået. Sammenlign modellen 1000 + 5*s**2 mm med tangenten ved s = 0. Finn hvor avstanden opp til laseren blir mindre enn 999 mm for s i meter mot høyre. Vurder hva modellen sier om den faktiske veien."
#| feedback-policy: measurement-study
import numpy as np

s = np.array([0, 0.2, 0.4, 0.5, 1])
modell = 1000 + 5*s**2
tangent = 1000
print("Avstand (m):", s)
print("Restledd (mm):", np.round(modell - tangent, 2))
print("Til laseren (mm):", np.round(2000 - modell, 2))
```

Hvilke to avstander i tabellen ligger på hver sin side av grensen? Bytt ut `0.5` med `0.45` og sammenlign med svaret ditt fra papir.

En kollega mener at dere nå vet nøyaktig hvor langt fra bunnen målebåndet vil vise 999 mm på sykkelveien. Er du enig? Hva ville du ha målt for å undersøke påstanden?

### Fra gjennomsnitt til stigning i ett punkt {#mean-value-theorem}

Tenk deg at en vogn har kjørt 8 meter på 2 sekunder. Da er gjennomsnittsfarten $4$ m/s. Hvis farten endrer seg jevnt, må speedometeret ha vist $4$ m/s minst én gang. Det kan ha skjedd flere ganger.

Vi prøver med en vogn som beveger seg framover og har posisjon $f(t)=t^2$ meter etter $t$ sekunder. Fra $t=1$ til $t=3$ går den fra 1 til 9 meter. Linjen gjennom disse to punktene på grafen kalles en *sekant*. Den har stigningstall

$$
\frac{f(3)-f(1)}{3-1}=\frac{9-1}{2}=4.
$$

Farten på et bestemt tidspunkt er stigningstallet til tangenten, $f'(t)=2t$.

```{.math-exercise}
#| label: felles-taylor-parallel-time
#| field-labels: Tid i sekunder
Når er tangenten parallell med sekanten? Løs $2t=4$.
$t=$ _[2] sekunder
```

For et sluttidspunkt $b>1$ er stigningstallet til sekanten $m=(b^2-1)/(b-1)$. Vi finner tidspunktet $a$ ved å løse $2a=m$. Hvilken av de to rette linjene ligger øverst? Forutsi hvor de berører eller skjærer grafen.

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

Endre `b` til 5. Her havner $a$ midt mellom start og slutt hver gang. Det er en egenskap ved denne parabelen. Hvis $f(t)=t^3$ på $[1,3]$, blir gjennomsnittsstigningen $13$, mens $f'(2)=12$.

**Middelverdisetningen** sier at vi alltid finner minst ett slikt punkt når grafen er sammenhengende og har en tangent med endelig stigningstall i hvert indre punkt. Mer presist må $f$ være kontinuerlig på det lukkede intervallet mellom $x_0$ og $x$, og deriverbar i det indre. For $x\ne x_0$ finnes det da et tall $a$ strengt mellom endepunktene slik at

$$
f'(a)=\frac{f(x)-f(x_0)}{x-x_0}.
$$

Ganger vi med steget $h=x-x_0$ og flytter $f(x_0)$ over, får vi

$$
f(x)=f(x_0)+f'(a)h.
$$

Her står det likhetstegn. Hvis vi kjenner en grense for hvor stor $\lvert f'\rvert$ kan være underveis, vet vi også hvor mye funksjonen kan endre seg, selv om vi aldri finner $a$.

### Fra restledd til feilgrense {#error-bounds}

Hvordan blir det hvis vi allerede har tatt med stigningstallet i startpunktet? For en funksjon med kontinuerlig andrederivert på intervallet gir **Taylors teorem** et punkt $a$ strengt mellom endepunktene slik at

$$
f(x)=\underbrace{f(x_0)+f'(x_0)h}_{P_1(x)}
+\underbrace{\frac{f''(a)}{2}h^2}_{R_2(x)}.
$$

Legg merke til forskjellen mellom to nesten like uttrykk. I $P_2$ regner vi med $f''(x_0)$ i startpunktet. I $R_2$ står det $f''(a)$ i et **ukjent punkt underveis**.

#### Tilbake til platen

For $f(t)=\sqrt{t}$ har vi $f''(t)=-1/(4t^{3/2})$.

1. **Finn intervallet.** Vi går fra $1$ til $1{,}1$. Steget er $0{,}1$.
2. **Finn en øvre grense for absoluttverdien.** Nevneren i $\lvert f''(t)\rvert=1/(4t^{3/2})$ vokser. Brøken er derfor størst ved $t=1$. Vi kan bruke $M=1/4$.
3. **Sett inn i restleddet.** Da får vi
   $$
   \lvert R_2(1{,}1)\rvert\le\frac{1/4}{2}\cdot(0{,}1)^2
   =0{,}00125.
   $$

Feilen er høyst $1{,}25$ mm. Det er for mye til at vi kan garantere én millimeters nøyaktighet med denne grensen.

```{.math-exercise}
#| label: felles-taylor-halved-bound
#| field-labels: Faktor for feilgrensen
Behold $M$ og halver steget. Hvilken brøkdel av den gamle feilgrensen får du når du bruker $Mh^2/2$?
Ny grense delt på gammel grense er _[1/4].
```

#### Den generelle regelen

Etter et Taylorpolynom av orden $k-1$ bruker vi den deriverte av orden $k$. Anta at $k\ge 1$ er et heltall, og at $f$ har kontinuerlige deriverte til og med orden $k$ på hele intervallet fra $x_0$ til $x$. For $x\ne x_0$ finnes det et tall $a$ strengt mellom dem slik at

$$
f(x)=P_{k-1}(x)+R_k(x),\qquad
R_k(x)=\frac{f^{(k)}(a)}{k!}h^k.
$$

Dette kalles *restleddet på Lagranges form*. I selve utviklingspunktet er restleddet null. Hvis $\lvert f^{(k)}(t)\rvert\le M$ på **hele** intervallet, er

$$
\lvert R_k(x)\rvert\le \frac{M}{k!}\lvert h\rvert^k.
$$

Prøv med $P_2$ for platen. Da trenger vi $k=3$. Vi har $f^{(3)}(t)=3/(8t^{5/2})$, som er positiv og høyst $3/8$ fra $1$ til $1{,}1$. Det gir

$$
0<R_3(1{,}1)\le\frac{3/8}{6}(0{,}1)^3=0{,}0000625.
$$

Feilen er høyst $0{,}0625$ mm. **Andre orden holder** for en toleranse på én millimeter. Vi vet til og med hvilken vei feilen går. Siden $P_2(1{,}1)=1{,}04875$, må riktig lengde i meter ligge mellom $1{,}04875$ og $1{,}0488125$.

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
**Hva skjer på venstre side av 1?**

Regn først med $h=0{,}1$. Hvilket av de to tallene i utskriften skal være størst?

Bytt så til `h = -0.1`. Da ligger den minste verdien av $t$ i den andre enden av intervallet. `min` velger det minste av de to tallene.
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-taylor-bound-vs-error
from math import sqrt

h = 0.1
t = min(1, 1 + h)
M = 3/(8*t**2.5)
grense = M*abs(h)**3/6
p2 = 1 + h/2 - h**2/8
feil = abs(sqrt(1 + h) - p2)
print("Grense i mm:", 1000*grense)
print("Feil i mm:", 1000*feil)
```
:::
:::::

Avstanden fra 1 er den samme i begge forsøkene. Hvorfor blir grensen likevel større mot venstre? Se hva som skjer med nevneren i $M$.

### Sinus med fire desimaler {#sine-accuracy}

For små vinkler i **radianer** bruker vi ofte $\sin x\approx x$. Hvor mange ledd trenger vi for å runde av $\sin(1)$ til fire desimaler?

Deriver $\sin x$ én gang om gangen og sett inn $x_0=0$.

| Orden | Funksjon eller derivert | Verdi i 0 |
|:---|:---|---:|
| 0 | $\sin x$ | 0 |
| 1 | $\cos x$ | 1 |
| 2 | $-\sin x$ | 0 |
| 3 | $-\cos x$ | $-1$ |
| 4 | $\sin x$ | 0 |

Mønsteret starter på nytt hver fjerde gang. Alle ledd med partallseksponent forsvinner. Dermed er $P_2(x)=P_1(x)=x$, og fire ledd med oddetallseksponent gir

$$
P_8(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}.
$$

Ved $x=1$ får vi $P_8(1)\approx0{,}8414682540$. Alle de deriverte til sinus er høyst 1 i absoluttverdi. Med $k=9$ kan vi derfor bruke grensen $1/9!<0{,}00000276$.

Selv om vi trekker grensen fra eller legger den til anslaget, blir vi mellom $0{,}84145$ og $0{,}84155$. Alle tallene i dette lille intervallet avrundes til **0,8415**. Derfor holder fire ledd.

### Fordypning · Hvor kommer fakultetet i restleddet fra? {#cauchy-mean-value}

**Beviset er ikke pensum.** Du kan gå videre til [flere variabler](#several-variables).

Cauchys middelverdisetning sammenligner endringene i to funksjoner $u$ og $v$. Anta at begge er kontinuerlige på intervallet mellom $x_0$ og $x$ og deriverbare i det indre, og at $v'$ aldri er null der. For $x\ne x_0$ finnes et tall $a$ strengt mellom endepunktene slik at

$$
\frac{u(x)-u(x_0)}{v(x)-v(x_0)}=\frac{u'(a)}{v'(a)}.
$$

Vi velger $u(t)=f(t)-P_{k-1}(t)$ og $v(t)=(t-x_0)^k/k!$. Begge er null i $x_0$. Det samme gjelder hver av de deriverte opp til og med orden $k-1$. Første gang får vi derfor

$$
\frac{u(x)}{v(x)}=\frac{u'(a_1)}{v'(a_1)}.
$$

Hvis $k\ge2$, kan vi bruke setningen igjen, nå på $u'$ og $v'$ mellom $x_0$ og $a_1$. Da får vi $u''(a_2)/v''(a_2)$. Vi kan fortsette til orden $k$ fordi alle de aktuelle deriverte av $v$ er forskjellige fra null i det indre av intervallene.

Etter $k$ derivasjoner er $P_{k-1}$ blitt null og $v$ blitt 1. Den siste brøken er derfor $f^{(k)}(a_k)$. Gang med $v(x)$, så har vi formelen for $R_k(x)$ med $a=a_k$.
