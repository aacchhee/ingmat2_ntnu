::: {.lesson-jumps}
[Lineær tilnærming](#linear-approximation) · [Andre orden](#second-order) · [Generell orden](#any-degree) · [Nøyaktighet](#accuracy)
:::

### Tilnærming med polynomer

Hvordan regner vi ut $\sqrt{1{,}1}$ for hånd? Vi kjenner $\sqrt{1}=1$. Hvis vi også vet hvor fort kvadratroten vokser nær $1$, kan vi anslå hvor mye verdien endrer seg når vi går fra $1$ til $1{,}1$.

Med Taylors teorem kan vi tilnærme en funksjon $f$ nær et valgt punkt $x_0$ med et polynom $P_k$ av grad høyst $k$. Vi kaller $x_0$ for *utviklingspunktet* og $k$ for *ordenen* til tilnærmingen.

**Læringsmål**

- Finn Taylorpolynomer for funksjoner av én variabel.
- Undersøk i Python hvordan nøyaktigheten avhenger av avstanden til utviklingspunktet.
- Forklar middelverdisetningen og bruk restleddet til å anslå feilen.
- Finn tangentplanet og Taylorpolynomet av andre orden for en funksjon av to variabler.
- Bruk andregradsleddene til å forklare hvordan vi kan klassifisere kritiske punkter.

### Lineær tilnærming {#linear-approximation}

La $f$ være deriverbar i $x_0$. Tangentlinjen gjennom $(x_0,f(x_0))$ har stigningstall $f'(x_0)$. Nær $x_0$ bruker vi derfor tilnærmingen

$$
f(x)\approx P_1(x)=f(x_0)+f'(x_0)(x-x_0).
$$

Dette kaller vi å *linearisere* $f$ rundt $x_0$.

### Eksempel 1 – små vinkler i geometrisk optikk

La $f(x)=\sin(x)$, der vinkelen $x$ er målt i radianer. Vi velger $x_0=0$. Da er $f(0)=0$ og $f'(0)=\cos(0)=1$. For små vinkler får vi

$$
\sin(x)\approx 0+1\cdot x=x.
$$

**Anvendelse i optikk (ikke pensum)**

Når lys går fra ett materiale til et annet, beskriver [Snells lov](https://snl.no/Snells_lov) hvordan lyset brytes,

$$
n_1\sin(\theta_1)=n_2\sin(\theta_2).
$$

Her er $n_1$ og $n_2$ brytningsindeksene til materialene. Vi måler innfallsvinkelen $\theta_1$ og brytningsvinkelen $\theta_2$ fra normalen til flaten. For små vinkler i radianer får vi $n_1\theta_1\approx n_2\theta_2$.

Tenk deg at lysstråler treffer en samlelinse parallelt med den optiske aksen. Strålene nær aksen samles omtrent i ett punkt, *brennpunktet*. For en tynn linse kaller vi avstanden fra linsens optiske sentrum til brennpunktet for *brennvidden*.

I en linse med sfærisk overflate kan strålene lenger fra aksen krysse den i andre punkter. Da får vi [sfærisk aberrasjon](https://no.wikipedia.org/wiki/Sfærisk_aberrasjon).

![Lys gjennom en samlelinse med én plan og én sfærisk flate.](/_includes/felles/at/04-taylor/lens.svg){fig-alt="Stråler nær den optiske aksen møtes lenger fra linsen enn stråler som treffer linsen nær kanten."}

### Eksempel 2 – en tangent til logaritmefunksjonen

Vi bruker den naturlige logaritmen $f(x)=\ln(x)$, definert for $x>0$. I Python skriver vi `np.log(x)`. Siden $\ln(0)$ er udefinert, velger vi heller $x_0=1$. Da er

$$
f(1)=0,\qquad f'(x)=\frac{1}{x},\qquad f'(1)=1.
$$

Den lineære tilnærmingen blir dermed

$$
\ln(x)\approx P_1(x)=0+1\cdot(x-1)=x-1.
$$

Se på avstanden mellom grafen og tangenten. Hva skjer når vi zoomer inn rundt $x=1$? Kjør koden først som den står. Bytt så ut intervallet fra `0.2` til `3` med intervallet fra `0.7` til `1.3` i `np.linspace`.

```{pyodide-python}
#| label: felles-taylor-log-tangent
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.2, 3, 281)
plt.plot(x, np.log(x), label="ln(x)")
plt.plot(x, x - 1, "--", label="Tangent")
plt.plot(1, 0, "ko")
plt.legend()
plt.show()
```

### Tilnærming av andre orden {#second-order}

Tangenten har samme verdi og stigningstall som funksjonen i $x_0$. Hvis også $f''(x_0)$ finnes, kan vi velge et polynom som i tillegg har samme andrederiverte i $x_0$. Vi får

$$
P_2(x)=f(x_0)+f'(x_0)(x-x_0)+\frac{f''(x_0)}{2}(x-x_0)^2.
$$

Hvor kommer faktoren $1/2$ fra? Deriverer vi $(x-x_0)^2$ to ganger, får vi $2$. Dermed er $P_2''(x_0)=f''(x_0)$.

### Eksempel 3 – en andregradstilnærming til logaritmen

For $f(x)=\ln(x)$ er $f''(x)=-x^{-2}$, slik at $f''(1)=-1$. Vi får

$$
\ln(x)\approx P_2(x)=(x-1)-\frac{1}{2}(x-1)^2.
$$

Kjør med begge intervallene fra eksempel 2. Sammenlign de to tilnærmingene nær $x=1$ og ved $x=3$.

```{pyodide-python}
#| label: felles-taylor-log-quadratic
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.2, 3, 281)
p1 = x - 1
p2 = p1 - p1**2/2

plt.plot(x, np.log(x), label="ln(x)")
plt.plot(x, p1, "--", label="Første orden")
plt.plot(x, p2, ":", label="Andre orden")
plt.legend()
plt.show()
```

Nær $1$ følger parabelen grafen tettere enn tangenten. Ved $x=3$ er $P_1(3)=2$, $P_2(3)=0$ og $\ln(3)\approx1{,}099$. Her er altså tangenten nærmest. Høyere orden gir ingen garanti for bedre nøyaktighet langt fra utviklingspunktet.

### Taylorpolynomer av vilkårlig grad {#any-degree}

La $k$ være et heltall med $k\ge 0$. Når $f$ har deriverte til og med orden $k$ i $x_0$, er *Taylorpolynomet av orden $k$* gitt ved

$$
P_k(x)=\sum_{j=0}^{k}\frac{f^{(j)}(x_0)}{j!}(x-x_0)^j.
$$

Her betyr $f^{(0)}=f$ og $0!=1$. Polynomet og funksjonen har samme verdi og samme deriverte til og med orden $k$ i $x_0$. Graden kan være lavere enn $k$ hvis $f^{(k)}(x_0)=0$.

Hvis $f$ har $k+1$ kontinuerlige deriverte nær $x_0$, er den absolutte feilen høyst en konstant ganger $|x-x_0|^{k+1}$ nær $x_0$. I avsnitt 4.2 finner vi en slik konstant.

### Eksempel 4 – Taylorpolynomet til logaritmen

Vi skal finne $P_k$ for $f(x)=\ln(x)$ rundt $x_0=1$. For $x>0$ har vi

$$
f'(x)=x^{-1},\quad f''(x)=-x^{-2},\quad
f^{(3)}(x)=2x^{-3},\quad f^{(4)}(x)=-6x^{-4}.
$$

For hvert heltall $j\ge1$ gir mønsteret $f^{(j)}(x)=(-1)^{j-1}(j-1)!\,x^{-j}$. Setter vi inn $x_0=1$, blir leddet av orden $j$

$$
\frac{f^{(j)}(1)}{j!}(x-1)^j
=(-1)^{j-1}\frac{(j-1)!}{j!}(x-1)^j
=(-1)^{j-1}\frac{(x-1)^j}{j}.
$$

Siden $\ln(1)=0$, får vi for $k\ge1$

$$
P_k(x)=\sum_{j=1}^{k}(-1)^{j-1}\frac{(x-1)^j}{j}.
$$

Sett $h=x-1$. For $k=3$ får vi

$$
P_3(x)=h-\frac{h^2}{2}+\frac{h^3}{3}.
$$

### Eksempel 5 – kvadratroten av 1,1

La oss bruke Taylorpolynomet av tredje orden rundt $x_0=1$ til å anslå $\sqrt{1{,}1}$. Funksjonen $f(x)=\sqrt{x}$ er definert for $x\ge0$. For $x>0$ har vi

$$
f'(x)=\frac12 x^{-1/2},\quad
f''(x)=-\frac14 x^{-3/2},\quad
f^{(3)}(x)=\frac38 x^{-5/2}.
$$

I utviklingspunktet er $f(1)=1$, $f'(1)=1/2$, $f''(1)=-1/4$ og $f^{(3)}(1)=3/8$. Skriver vi $x=1+h$, får vi

$$
\begin{aligned}
P_3(1+h)&=1+\frac12 h-\frac{1}{4\cdot 2!}h^2+\frac{3}{8\cdot3!}h^3\\
&=1+\frac12 h-\frac18 h^2+\frac1{16}h^3.
\end{aligned}
$$

Nå setter vi inn $h=0{,}1$ og regner for hånd,

$$
\begin{aligned}
\sqrt{1{,}1}=f(1+0{,}1)&\approx P_3(1+0{,}1)\\
&=1+0{,}05-0{,}00125+0{,}0000625\\
&=1{,}0488125.
\end{aligned}
$$

### Nøyaktigheten til tilnærmingen {#accuracy}

En kalkulator gir $\sqrt{1{,}1}=1{,}048808848\ldots$. Anslaget vårt er altså omtrent $0{,}00000365$ for høyt. Kunne vi sagt noe om nøyaktigheten uten kalkulator? I [avsnitt 4.2](#restledd) bruker vi restleddet til å finne en feilgrense for både kvadratroten og logaritmen.
