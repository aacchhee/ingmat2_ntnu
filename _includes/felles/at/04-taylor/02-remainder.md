::: {.lesson-jumps}
[Middelverdisetningen](#mean-value-theorem) · [Cauchys middelverdisetning](#cauchy-mean-value) · [Feilestimering](#error-bounds)
:::

### Feilen i en Taylortilnærming {#feilen-i-en-taylor-tilnærming}

Vi får et anslag på $f(x)$ ved å sette $x$ inn i Taylorpolynomet. Hvor mye kan anslaget bomme? Vi kaller differansen mellom funksjonsverdien og anslaget for *restleddet*. Bruker vi polynomet av orden $k-1$, skriver vi

$$
R_k(x)=f(x)-P_{k-1}(x).
$$

Indeksen $k$ forteller hvilken derivert vi skal bruke for å anslå den absolutte feilen $|R_k(x)|$.

### Middelverdisetningen {#mean-value-theorem}

La $x_0$ og $x$ være to forskjellige tall. Vi skriver $I$ for det lukkede intervallet med disse endepunktene, uansett hvilket tall som er størst.

Hvis $f$ er kontinuerlig på $I$ og deriverbar i det indre av $I$, finnes det et tall $a$ strengt mellom $x_0$ og $x$ slik at

$$
f(x)=f(x_0)+f'(a)(x-x_0).
$$

Dette er Taylors teorem i det enkleste tilfellet. Vi bruker konstanten $P_0(x)=f(x_0)$ som anslag og får restleddet $R_1(x)=f'(a)(x-x_0)$.

Hva skjer hvis vi bruker middelverdisetningen én gang til? Anta nå at $f$ har to kontinuerlige deriverte på $I$. Da kan vi bruke setningen på $f'$ mellom $x_0$ og $a$. For et tall $b$ strengt mellom disse to punktene har vi

$$
f'(a)=f'(x_0)+f''(b)(a-x_0).
$$

Setter vi dette inn i den første formelen, får vi

$$
\begin{aligned}
f(x)&=f(x_0)+\big(f'(x_0)+f''(b)(a-x_0)\big)(x-x_0)\\
&=P_1(x)+f''(b)(a-x_0)(x-x_0).
\end{aligned}
$$

Vi kjenner ikke $a$, så vi kan ikke uten videre erstatte $a-x_0$ med $(x-x_0)/2$. Med Cauchys middelverdisetning finner vi en formel for $R_2$ med bare ett ukjent punkt.

### Eksempel 1 – middelverdisetningen i praksis

Vi ser på funksjonen

$$
f(x)=x+(x-1)(x-2)(x-3),\qquad 1\le x\le 3.
$$

Vi har $f(1)=1$ og $f(3)=3$. Stigningstallet til sekanten gjennom $(1,1)$ og $(3,3)$ er derfor

$$
\frac{f(3)-f(1)}{3-1}=1.
$$

Middelverdisetningen sier at det finnes minst ett tall $a$ mellom 1 og 3 der tangenten er parallell med sekanten. La oss finne alle slike $a$. Produktregelen gir

$$
\begin{aligned}
f'(x)&=1+(x-1)(x-2)+(x-1)(x-3)+(x-2)(x-3)\\
&=3x^2-12x+12=3(x-2)^2.
\end{aligned}
$$

Ligningen $f'(a)=1$ gir $3(a-2)^2=1$. Begge løsningene

$$
a=2\pm\frac{1}{\sqrt{3}}
$$

ligger i intervallet $(1,3)$. Hver tangent har ligningen $y=f(a)+(x-a)$.

```{pyodide-python}
#| label: felles-taylor-mean-value
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x + (x - 1)*(x - 2)*(x - 3)

x = np.linspace(1, 3, 201)
a1 = 2 - 1/np.sqrt(3)
a2 = 2 + 1/np.sqrt(3)

plt.plot(x, x, "--", label="Sekant")
plt.plot(x, f(x), label="f(x)")
plt.plot(x, f(a1) + (x - a1), "g", label="Tangenter")
plt.plot(x, f(a2) + (x - a2), "g")
plt.plot([a1, a2], [f(a1), f(a2)], "ko")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()
```

### Cauchys middelverdisetning {#cauchy-mean-value}

**Beviset i dette avsnittet er ikke pensum.** Du kan gå rett til [feilgrensene](#error-bounds).

La $f$ og $g$ være kontinuerlige på $I$ og deriverbare i det indre av $I$. Anta i tillegg at $g'(t)\ne0$ i hele det indre. Da er $g(x)\ne g(x_0)$ ved middelverdisetningen, og Cauchys middelverdisetning gir et tall $a$ strengt mellom $x_0$ og $x$ slik at

$$
\frac{f(x)-f(x_0)}{g(x)-g(x_0)}=\frac{f'(a)}{g'(a)}.
$$

**Fra Cauchys setning til Taylors teorem**

La $k\ge1$ være et heltall og anta at $f$ har $k$ kontinuerlige deriverte på $I$. Vi bruker Cauchys setning på funksjonene

$$
\begin{aligned}
R_k(t)&=f(t)-\sum_{j=0}^{k-1}\frac{f^{(j)}(x_0)}{j!}(t-x_0)^j,\\
g_k(t)&=\frac{(t-x_0)^k}{k!}.
\end{aligned}
$$

Taylorpolynomet har samme verdi og samme deriverte som $f$ i $x_0$ til og med orden $k-1$. Dermed er

$$
R_k^{(j)}(x_0)=g_k^{(j)}(x_0)=0,\qquad 0\le j<k.
$$

Første gang vi bruker Cauchys setning, får vi et tall $a_1$ strengt mellom $x_0$ og $x$ slik at

$$
\frac{R_k(x)}{g_k(x)}
=\frac{R_k(x)-R_k(x_0)}{g_k(x)-g_k(x_0)}
=\frac{R'_k(a_1)}{g'_k(a_1)}.
$$

For $k=1$ er vi allerede ferdige. Hvis $k\ge2$, kan vi bruke setningen på $R'_k$ og $g'_k$ mellom $x_0$ og $a_1$. Da får vi

$$
\frac{R'_k(a_1)-R'_k(x_0)}{g'_k(a_1)-g'_k(x_0)}
=\frac{R''_k(a_2)}{g''_k(a_2)}.
$$

Vi fortsetter på samme måte. Med $a_0=x$ ligger hvert $a_j$ strengt mellom $x_0$ og $a_{j-1}$. For $1\le j\le k$ er $g_k^{(j)}(t)=(t-x_0)^{k-j}/(k-j)!$ forskjellig fra null i det indre av hvert slikt intervall.

Etter $k$ anvendelser får vi

$$
\frac{R_k(x)}{g_k(x)}
=\frac{R_k^{(k)}(a_k)}{g_k^{(k)}(a_k)}
=f^{(k)}(a_k),
$$

siden den deriverte av orden $k$ er null for $P_{k-1}$ og én for $g_k$. Vi ganger med $g_k(x)$ og skriver $a$ for $a_k$.

### Feilgrenser for Taylorpolynomer {#error-bounds}

La $k\ge1$ være et heltall, og la $f$ ha $k$ kontinuerlige deriverte på det lukkede intervallet $I$ med endepunkter $x_0$ og $x$. Når $x\ne x_0$, gir **Taylors teorem** med restledd på Lagranges form

$$
f(x)=P_{k-1}(x)+R_k(x),\qquad
R_k(x)=\frac{f^{(k)}(a)}{k!}(x-x_0)^k.
$$

Punktet $a$ ligger strengt mellom $x_0$ og $x$ og kan avhenge av $x$. Når $x=x_0$, er restleddet null.

Vi trenger ikke finne $a$ for å få en feilgrense. Siden $f^{(k)}$ er kontinuerlig, har $|f^{(k)}|$ en største verdi på $I$. Dermed får vi

$$
|R_k(x)|\le \frac{|x-x_0|^k}{k!}\max_{t\in I}|f^{(k)}(t)|.
$$

**Hvor nøyaktig var anslaget for kvadratroten?**

I avsnitt 4.1 brukte vi $P_3(1{,}1)=1{,}0488125$. For $f(x)=\sqrt{x}$ er $f^{(4)}(t)=-15t^{-7/2}/16$ for $t>0$. På intervallet fra $1$ til $1{,}1$ er absoluttverdien størst i $t=1$. Det gir

$$
|R_4(1{,}1)|\le\frac{(0{,}1)^4}{4!}\frac{15}{16}
=0{,}00000390625.
$$

Den fjerdederiverte er negativ på hele intervallet. Derfor er anslaget for høyt, og vi vet nå at feilen er mindre enn fire milliondeler.

### Eksempel 2 – feilen i en tilnærming til logaritmen

Hvor stor er feilen når vi bruker $P_2$ rundt $x_0=1$ til å anslå $\ln(2)$?

$$
\ln(2)\approx P_2(2)=(2-1)-\frac12(2-1)^2=\frac12.
$$

For $f(x)=\ln(x)$ har vi $f^{(3)}(t)=2t^{-3}$ for $t>0$. Når $x>1$, gir Taylors teorem

$$
R_3(x)=\frac{(x-1)^3}{3!}\frac{2}{a^3}
=\frac{(x-1)^3}{3a^3},\qquad 1<a<x.
$$

Setter vi $x=2$, får vi $R_3(2)=1/(3a^3)$ med $1<a<2$. Dermed er

$$
0<R_3(2)<\frac13.
$$

Til sammenligning er den faktiske feilen $R_3(2)=\ln(2)-1/2\approx0{,}193$.

### Eksempel 3 – sinus med fire desimaler

Hvor mange ledd trenger vi for å finne $\sin(1)$ avrundet til fire desimaler? Vi måler vinkelen i radianer og utvikler rundt $x_0=0$.

For $f(x)=\sin(x)$ har vi $f'(x)=\cos(x)$, $f''(x)=-\sin(x)$ og $f^{(3)}(x)=-\cos(x)$. For hvert heltall $j\ge0$ får vi

$$
\begin{aligned}
f^{(2j)}(x)&=(-1)^j\sin(x), & f^{(2j)}(0)&=0,\\
f^{(2j+1)}(x)&=(-1)^j\cos(x), & f^{(2j+1)}(0)&=(-1)^j.
\end{aligned}
$$

Alle ledd med partallseksponent forsvinner. Taylorpolynomet av orden $2k$ har altså $k$ ledd når $k\ge1$,

$$
P_{2k}(x)=\sum_{j=0}^{k-1}(-1)^j\frac{x^{2j+1}}{(2j+1)!}.
$$

For $x\ne0$ er restleddet

$$
R_{2k+1}(x)=(-1)^k\frac{x^{2k+1}\cos(a)}{(2k+1)!},
$$

der $a$ ligger strengt mellom $0$ og $x$. For $x=1$ er $0<\cos(1)\le\cos(a)\le1$. Derfor er

$$
\frac{\cos(1)}{(2k+1)!}
\le |R_{2k+1}(1)|\le\frac{1}{(2k+1)!}.
$$

**Holder det med tre ledd?** For $k\le3$ er feilen minst $\cos(1)/7!\approx0{,}0001072$. Det er mer enn avstanden $0{,}0001$ mellom to tall med fire desimaler som følger etter hverandre. Anslaget og den eksakte verdien kan derfor ikke avrundes til samme tall.

**Vi prøver fire ledd.** For $k=4$ får vi

$$
\begin{aligned}
P_8(1)&=1-\frac{1}{3!}+\frac{1}{5!}-\frac{1}{7!}\\
&=1-\frac16+\frac{1}{120}-\frac{1}{5040}\\
&=0{,}841468253968\ldots
\end{aligned}
$$

Nå er feilen høyst $1/9!<0{,}00000276$. Selv om vi trekker denne grensen fra eller legger den til anslaget, ligger vi mellom $0{,}84145$ og $0{,}84155$. Hele intervallet avrundes til samme tall. Fire ledd er altså nok til å slå fast at $\sin(1)\approx0{,}8415$.
