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
#| field-labels: Endring i stigning nordover, Endring i stigning østover
For bakken vår er $h_y=-0{,}08y$. Hvor mye endres denne stigningen per meter når vi går nordover? Hva om vi går østover? Svar i prosentpoeng per meter.
Nordover _[-8]
Østover _[0]
```

### Blandede deriverte {#mixed-derivatives}

Mål stigningen mot øst. Gå så én meter nordover og mål mot øst på nytt. Kan de to målingene bli forskjellige?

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
Sett inn $x=-2$ og $y=3$ i hessematrisen til $f(x,y)=x^2y$.
$H_f(-2,3)=$ mat[6,-4;-4,0]
```

::: {.reading-step title="Gå i dybden · Hessematrisen i tre variabler"}

For $f(x,y,z)=x^2yz$ har vi tre stigninger,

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

Hvilke to ledd på diagonalen er alltid null? Når blir også det tredje null?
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

Tenk deg et loddrett snitt gjennom bunnen av en skål. Snittet krummer oppover uansett hvilken retning du velger. I en hestesadel krummer ett snitt gjennom midten oppover og et annet nedover. Hvordan kan vi oppdage det med noen få høydemålinger?

Vi kan sjekke krumningen med tre målinger på linje. La $d$ være avstanden mellom nabopunktene. Sammenlign stigningen fra venstre inn mot midten med stigningen videre mot høyre. Endringen i stigning delt på $d$ gir

$$
f_{xx}(x,y)\approx
\frac{f(x+d,y)-2f(x,y)+f(x-d,y)}{d^2}.
$$

Start med skålen $f(x,y)=x^2+y^2$. Koden gjør én måling i midten og to på hver akse. Hva skjer med de to svarene dersom du bare bytter `+ y**2` med `- y**2`?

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

For skålen er begge de andrederiverte langs aksene positive. På sadelflaten $z=x^2-y^2$ har de motsatt fortegn. Begge flatene har likevel vannrett tangentplan i $(0,0)$. I [neste kapittel](felles-03-extrema.qmd#critical-points) bruker vi hessematrisen til å skille mellom slike punkter.

::: {.reading-step title="Gå i dybden · Den andrederiverte på skrå"}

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
