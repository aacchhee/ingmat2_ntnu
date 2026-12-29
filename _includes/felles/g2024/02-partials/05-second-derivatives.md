::: {.lesson-jumps}
[Stigning](#changing-slope) · [Blandede deriverte](#mixed-derivatives) · [Hessematrisen](#hessian-matrix) · [Tre målinger](#three-heights)
:::

### Blir bakken brattere eller slakere? {#changing-slope}

På [turen østover](#east-profile) var stigningen $-6\,\%$ ved $x=1$. Én meter lenger øst er den $-12\,\%$. Nå går det brattere nedover. Vi har målt en endring i **selve stigningen** på $-6$ prosentpoeng per meter.

Ta fram høydeformelen og deriver to ganger med hensyn på $x$,

$$
\begin{aligned}
h(x,y)&=10-0{,}03x^2-0{,}04y^2,\\
h_x(x,y)&=-0{,}06x,\\
h_{xx}(x,y)&=-0{,}06.
\end{aligned}
$$

Vi kaller $h_{xx}$ en **andrederivert**. At den er negativ, betyr at stigningstallet blir mindre når vi går østover. Det kan bety to forskjellige ting.

| Hvor går vi østover? | Stigning ved start | Hva skjer like etter start? |
|---|---:|---|
| Fra $x=-1$ | $+6\,\%$ | Oppoverbakken blir slakere. |
| Fra $x=1$ | $-6\,\%$ | Nedoverbakken blir brattere. |

```{.math-exercise}
#| label: felles-partials-north-bend
#| partial-credit: true
#| field-labels: Endring per meter mot nord, Endring per meter mot øst
I en bakke øker $x$ mot øst og $y$ mot nord. Alle mål er i meter. Stigningen mot nord i m/m er $h_y(x,y)=-0{,}08y$.
Du måler alltid stigningen mot nord. Hvor mye endrer den seg når du flytter deg én meter i hver av retningene under?
Én meter mot nord _[-8] prosentpoeng
Én meter mot øst _[0] prosentpoeng
```

### Blandede deriverte {#mixed-derivatives}

Bytt om på retningene. Mål stigningen mot øst, gå én meter nordover og mål mot øst på nytt. Kan de to målingene bli forskjellige hvis $x$ og $y$ opptrer i samme produkt?

På flaten $f(x,y)=x^2y$ er stigningen mot øst $f_x=2xy$. Når $x=1$ og $y=1$, er den 2. Flytter vi oss nordover til $y=2$, blir den 4. Her påvirker altså $y$ stigningen i $x$-retningen.

Vi finner endringen ved å derivere $f_x$ med hensyn på $y$. Dette kalles en **blandet derivert**,

$$
f_{xy}=\frac{\partial}{\partial y}(f_x)
=\frac{\partial^2 f}{\partial y\,\partial x}
=\frac{\partial}{\partial y}(2xy)=2x.
$$

Vi leser $f_{xy}$ fra venstre mot høyre, først $x$, så $y$. I brøken starter vi med den bokstaven som står lengst til høyre i nevneren.

Hva om vi bytter rekkefølge? Da begynner vi med $f_y=x^2$ og deriverer med hensyn på $x$. Vi får $f_{yx}=2x$. De to svarene er like!

### Hessematrisen {#hessian-matrix}

Det er lett å holde orden på utregningene hvis vi starter med én rad for hver av de to stigningene.

| Start med | Deriver med hensyn på $x$ | Deriver med hensyn på $y$ |
|---|---:|---:|
| $f_x=2xy$ | $f_{xx}=2y$ | $f_{xy}=2x$ |
| $f_y=x^2$ | $f_{yx}=2x$ | $f_{yy}=0$ |

Skriver vi svarene som en matrise, får vi **hessematrisen**,

$$
H_f(x,y)=
\begin{pmatrix}
f_{xx}&f_{xy}\\
f_{yx}&f_{yy}
\end{pmatrix}
=\begin{pmatrix}
2y&2x\\
2x&0
\end{pmatrix}.
$$

Når alle første- og andrederiverte er kontinuerlige i et område, skriver vi $f\in C^2$ der. Da er $f_{xy}=f_{yx}$. Matrisen er **symmetrisk**, altså lik på hver side av diagonalen fra øverst til venstre til nederst til høyre. Bruk gjerne dette som en kontroll.

```{.math-exercise}
#| label: felles-partials-hessian-point
#| partial-credit: true
Finn hessematrisen til $f(x,y)=x^2y$ i punktet $(-2,3)$. Bruk rekkefølgen $x,y$ for både rader og kolonner.
$H_f(-2,3)=$ mat[6,-4;-4,0]
```

::: {.reading-step title="Gå i dybden · Hessematrisen i tre variabler"}

Hvordan holder vi orden på de andrederiverte når også $z$ kan variere? Vi trenger én rad og én kolonne for hver variabel. For $f(x,y,z)=x^2yz$ har vi tre stigninger,

$$
f_x=2xyz,\qquad f_y=x^2z,\qquad f_z=x^2y.
$$

For å få første rad deriverer du $2xyz$ med hensyn på $x$, $y$ og $z$ hver for seg. Hver gang starter du med $2xyz$. Gjør det samme med de to andre stigningene,

$$
H_f(x,y,z)=
\begin{pmatrix}
2yz & 2xz & 2xy\\
2xz & 0 & x^2\\
2xy & x^2 & 0
\end{pmatrix}.
$$

Hvilke ledd på diagonalen er null i alle punkter? Forklar det ut fra hvordan $y$ og $z$ inngår i $f$. Hva må til for at hele diagonalen skal bli null?
:::

::: {.reading-step title="Gå i dybden · Når rekkefølgen har betydning"}

Hva kan gå galt hvis de andrederiverte ikke er kontinuerlige? Sett $f(0,0)=0$ og bruk denne formelen ellers,

$$
f(x,y)=xy\,\frac{x^2-y^2}{x^2+y^2}.
$$

Langs begge aksene er funksjonen null. I origo er derfor begge de første partiellderiverte null. Vi kan finne $f_x(0,y)$ uten å derivere hele brøken. Hold $y$ fast og ta et lite steg $d$ i $x$-retningen,

$$
\frac{f(d,y)-f(0,y)}{d}=y\,\frac{d^2-y^2}{d^2+y^2}.
$$

For $y\ne0$ nærmer dette seg $-y$ når $d$ nærmer seg null. Vi får $f_x(0,y)=-y$, og det passer også når $y=0$. Et tilsvarende steg i $y$-retningen gir $f_y(x,0)=x$. Dermed er

$$
f_{xy}(0,0)=-1,\qquad f_{yx}(0,0)=1.
$$

Begge finnes, men de er ulike. Kravet om kontinuerlige andrederiverte beskytter oss mot slike overraskelser.
:::

### Tre målinger langs en linje {#three-heights}

Har vi bare målte høyder, kan vi likevel undersøke hvordan stigningen endrer seg. Vi prøver metoden på to flater der vi kjenner formen.

Tenk deg et loddrett snitt gjennom bunnen av en skål. Snittet krummer oppover uansett hvilken retning du velger. I en hestesadel krummer ett snitt gjennom midten oppover og et annet nedover. Hvordan kan vi oppdage det med noen få høydemålinger?

Vi kan sjekke krumningen med tre målinger på linje. La $d$ være avstanden mellom nabopunktene. I $x$-retningen sammenligner vi stigningen fra venstre inn mot midten med stigningen videre mot høyre. Endringen i stigning delt på $d$ gir

$$
f_{xx}(x,y)\approx
\frac{f(x+d,y)-2f(x,y)+f(x-d,y)}{d^2}.
$$

I $y$-retningen flytter vi i stedet $y$ med $\pm d$. Start med skålen $f(x,y)=x^2+y^2$. Koden bruker høyden i origo og to høyder til på hver akse. Hva skjer med de to svarene dersom du bare bytter `+ y**2` med `- y**2`?

```{.pyodide-python}
#| label: felles-partials-three-heights
def f(x, y):
    return x**2 + y**2

x, y = 0, 0
d = 0.1
midt = f(x, y)
fxx = (f(x+d, y) - 2*midt + f(x-d, y))/d**2
fyy = (f(x, y+d) - 2*midt + f(x, y-d))/d**2
print("Andrederivert langs x", fxx)
print("Andrederivert langs y", fyy)
```

#### Fra tre målinger til en hel rad {#row-curvature}

Ta vest, midten og øst fra [tomta](#grid-neighbours). Med 3 m mellom punktene er telleren $10{,}10-2\cdot10{,}26+10{,}46=0{,}04$ m. Del på $3^2$ for å anslå den andrederiverte i m$^{-1}$. Hva skjer hvis bare midtmålingen blir 1 cm høyere?

```{.pyodide-python}
#| label: felles-partials-row-curvature
import numpy as np

rad = np.array([10.10, 10.26, 10.46, 10.36, 10.55])
d = 3
for j in range(1, len(rad) - 1):
    vest, midt, ost = rad[j-1], rad[j], rad[j+1]
    print(j, "Første (m/m)", round((ost - vest)/(2*d), 4))
    print(j, "Andre (1/m)", round((vest - 2*midt + ost)/d**2, 4))
```

Bytt `10.26` til `10.27`. Hvorfor er det bare den andrederiverte som endres ved `j = 1`? Hva skjer ved `j = 2`? Løkken hopper over endene og leser hver gang fra den samme raden. I [PDE](pde-02-grid.qmd#second-derivative) trenger vi de samme tre verdiene. Når vi beregner nye høyder eller temperaturer, må de lagres for seg til hele raden er ferdig.

For skålen er begge de andrederiverte langs aksene positive. På sadelflaten $z=x^2-y^2$ har de motsatt fortegn. Begge flatene har likevel vannrett tangentplan i $(0,0)$. I [neste kapittel](felles-03-extrema.qmd#critical-points) bruker vi hessematrisen til å skille mellom slike punkter.

::: {.reading-step title="Gå i dybden · Den andrederiverte på skrå"}

På en sti som går på skrå, endrer vi begge koordinatene samtidig. Da kan også de blandede deriverte bidra.

La $\vec n$ og $\vec m$ være to faste enhetsvektorer og $f\in C^2$. Vi ser først i retningen $\vec n$ og måler stigningen. Så går vi i retningen $\vec m$ og undersøker hvordan den første stigningen endrer seg. Da kan vi bruke hessematrisen,

$$
D_{\vec m}(D_{\vec n}f)=\vec m^{\,T}H_f\vec n.
$$

Her står $\vec n$ som kolonne og $\vec m^{\,T}$ som rad. Går vi samme vei som vi ser, altså $\vec m=\vec n$, får vi den andrederiverte av høydeprofilen.

Vi kan sjekke dette på stien mot skiltet i fane 2.1. Da er $\vec n=(-3/5,-4/5)$ og hessematrisen har $-0{,}06$ og $-0{,}08$ på diagonalen og null ellers. Ganger vi først matrisen med kolonnen, får vi tallene $0{,}036$ og $0{,}064$. Til slutt tar vi skalarproduktet med $\vec n$,

$$
-\tfrac35\cdot0{,}036-\tfrac45\cdot0{,}064=-0{,}0728.
$$

Dette er akkurat det vi får når vi deriverer $g(s)=9{,}93+0{,}10s-0{,}0364s^2$ to ganger.
:::
