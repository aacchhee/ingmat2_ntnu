::: {.lesson-jumps}
[Tre målinger](#three-heights) · [En hel rad](#row-curvature) · [Fra en formel](#changing-slope) · [Blandede deriverte](#mixed-derivatives) · [Hessematrisen](#hessian-matrix)
:::

### Tre målinger langs en linje {#three-heights}

Vi undersøker en gulvplate med simulerte målinger. Midt på platen setter vi høyden til null. Én meter fra midten ligger alle fire målepunktene 1 mm lavere. Er vi sikre på at det går nedover **alle** veier fra midten?

Tabellen viser høyder i millimeter. Fra midten måler vi $x$ mot øst og $y$ mot nord, begge i meter. Som på [tomta](felles-02-partials.qmd#grid-neighbours) øker $y$ nedover i tabellen.

| $y$ / $x$ | −1 | 0 | 1 |
|---|---:|---:|---:|
| **−1** | ? | −1 | ? |
| **0** | −1 | 0 | −1 |
| **1** | ? | −1 | ? |

Les den midterste raden fra vest mot øst. [Stigningen gjennom midten](felles-02-partials.qmd#slope-measurements) anslår vi til $(-1-(-1))/2=0$ mm/m. Men på vei inn mot midten stiger vi 1 mm på én meter. På vei ut synker vi like mye. Stigningen har gått fra $+1$ til $-1$ mm/m.

Hvor fort endrer **stigningen** seg? Vi kaller dette den **andrederiverte**. Med avstand $d$ mellom nabopunktene deler vi forskjellen mellom de to stigningstallene på $d$.

$$
\begin{aligned}
h_{xx}&\approx\frac{(-1-0)/1-(0-(-1))/1}{1}\\
&=-2\ \text{mm/m}^2.
\end{aligned}
$$

Samler vi brøkene, får vi en regel som også virker når avstanden er en annen enn én meter. Midtmålingen inngår i begge stigningstallene.

$$
h_{xx}(x,y)\approx
\frac{h(x+d,y)-2h(x,y)+h(x-d,y)}{d^2}.
$$

Bruk den midterste kolonnen til å anslå $h_{yy}$ for hånd. Hva skjer med begge svarene hvis du endrer bare midtmålingen fra $0$ til $-2$ mm? Tegn de to snittene før du kjører koden.

```{.pyodide-python}
#| label: felles-partials-three-heights
vest, midt, ost = -1, 0, -1
sor, nord = -1, -1
d = 1  # meter
hxx = (ost - 2*midt + vest)/d**2
hyy = (nord - 2*midt + sor)/d**2
print("Mot øst (mm/m²)", hxx)
print("Mot nord (mm/m²)", hyy)
```

Sett `midt` tilbake til `0`. Velg ett av spørsmålstegnene i tabellen. Hvilken måleverdi der ville vist at midten ikke er høyest på platen? Vi undersøker [hva som skjer på skrå](#plate-diagonal) etter at vi har lært å regne med begge retningene samtidig.

Vi bruker samme regnestykke i [PDE](pde-02-grid.qmd#second-derivative). Der vil vi trenge tre naboverdier om gangen langs en hel rad.

::: {.reading-step title="Gå i dybden · Fra tre målinger til en hel rad"}

#### Hvordan påvirker én måling naboene? {#row-curvature}

Ta vest, midten og øst fra [tomta](felles-02-partials.qmd#grid-neighbours). Med 3 m mellom punktene er telleren $10{,}10-2\cdot10{,}26+10{,}46=0{,}04$ m. Del på $3^2$ for å anslå den andrederiverte i m$^{-1}$. Hva skjer hvis bare midtmålingen blir 1 cm høyere?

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

Bytt `10.26` til `10.27`. Hvorfor er det bare den andrederiverte som endres ved `j = 1`? Hva skjer ved `j = 2`? Løkken hopper over endene og leser hver gang fra den samme raden. Når vi beregner nye høyder eller temperaturer, må de lagres for seg til hele raden er ferdig.

:::

### Blir bakken brattere eller slakere? {#changing-slope}

På [turen østover](felles-02-partials.qmd#east-profile) var stigningen $-6\,\%$ ved $x=1$. Én meter lenger øst er den $-12\,\%$. Nå går det brattere nedover. Vi har målt en endring i **selve stigningen** på $-6$ prosentpoeng per meter.

Ta fram høydeformelen og deriver to ganger med hensyn på $x$,

$$
\begin{aligned}
h(x,y)&=10-0{,}03x^2-0{,}04y^2,\\
h_x(x,y)&=-0{,}06x,\\
h_{xx}(x,y)&=-0{,}06.
\end{aligned}
$$

At $h_{xx}$ er negativ, betyr at stigningstallet blir mindre når vi går østover. Det kan bety to forskjellige ting.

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

::: {.reading-step title="Gå i dybden · Deriver én gang til i Python"}

Hvordan endrer stigningen seg i $x$-retningen? La $f(x,y)=x^3+xy$. Da er $f_x(x,y)=3x^2+y$. Vi vil anslå [den andrederiverte](#changing-slope) $f_{xx}$ ved å måle hvordan $f_x$ endrer seg.

Startkoden anslår $f_x$ fra [to verdier av $f$](felles-02-partials.qmd#slope-measurements). Den holder $y$ fast og bruker et steg $h=0{,}001$. For å anslå $f_{xx}$ kan vi bruke samme metode på $f_x$,

$$
f_{xx}(x,y)\approx \frac{f_x(x+h,y)-f_x(x-h,y)}{2h}.
$$

Endre `hoyre` og `venstre` i `derivert(x, y)` slik at funksjonen returnerer dette anslaget som ett tall. Behold begge argumentene. Kontroller svaret for `derivert(3, 1)` ved å derivere for hånd.

```{.pyodide-python}
#| label: felles-partials-second-derivative
#| feedback-policy: measurement-study
#| task: Bruk vanlig Python uten SymPy. La f(x,y)=x^3+xy, slik at f_x(x,y)=3x^2+y. Startkoden anslår f_x fra to verdier av f. Endre hoyre og venstre i derivert(x, y) slik at den anslår f_xx fra to verdier av f_x med steget h=0,001. Hold y fast og returner differansen delt på 2h som ett tall. Behold begge argumentene. Kontroller resultatet for (3,1) for hånd.
def derivert(x, y):
    h = 0.001
    # f(x, y) = x**3 + x*y i x + h og i x - h
    hoyre = (x + h)**3 + (x + h)*y
    venstre = (x - h)**3 + (x - h)*y
    # Differansen delt på 2h gir omtrent den deriverte av uttrykket over
    return (hoyre - venstre)/(2*h)

print(derivert(3, 1))
```

Bytt `3` med `-3`. Hva skjer med fortegnet? Hva skjer hvis du bare endrer `y`?
:::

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

::: {.reading-step title="Gå i dybden · Hvilken vei heller blyanten?"}
Tenk deg en tynn plate som er vridd litt. Vi måler avstand i meter fra midten, $x$ mot øst og $y$ mot nord. Høyden i millimeter er $f(x,y)=xy$. Legg en blyant på platen i retning øst–vest. Hvilken ende av blyanten ligger høyest?

Én meter sør for midten er $y=-1$. Der er høyden $-x$, så blyanten heller **nedover mot øst**. Én meter nord for midten er $y=1$. Der er høyden $x$, og blyanten heller **oppover mot øst**.

På de to meterne nordover har stigningen mot øst gått fra $-1$ til $1$ mm/m. Endringen per meter er $(1-(-1))/2=1$ mm/m². Det er akkurat det vi får når vi først finner $f_x=y$ og så $f_{xy}=1$. Hvor på platen ligger blyanten vannrett?
:::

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

::: {.reading-step title="Gå i dybden · Den andrederiverte på skrå"}

På en sti som går på skrå, endrer vi begge koordinatene samtidig. Da kan også de blandede deriverte bidra.

La $\vec n$ og $\vec m$ være to faste enhetsvektorer og $f\in C^2$. Vi ser først i retningen $\vec n$ og måler stigningen. Så går vi i retningen $\vec m$ og undersøker hvordan den første stigningen endrer seg. Da kan vi bruke hessematrisen,

$$
D_{\vec m}(D_{\vec n}f)=\vec m^{\,T}H_f\vec n.
$$

Her står $\vec n$ som kolonne og $\vec m^{\,T}$ som rad. Går vi samme vei som vi ser, altså $\vec m=\vec n$, får vi den andrederiverte av høydeprofilen.

Vi kan sjekke dette på [stien mot skiltet](felles-02-partials.qmd#straight-line). Da er $\vec n=(-3/5,-4/5)$ og hessematrisen har $-0{,}06$ og $-0{,}08$ på diagonalen og null ellers. Ganger vi først matrisen med kolonnen, får vi tallene $0{,}036$ og $0{,}064$. Til slutt tar vi skalarproduktet med $\vec n$,

$$
-\tfrac35\cdot0{,}036-\tfrac45\cdot0{,}064=-0{,}0728.
$$

Dette er akkurat det vi får når vi deriverer $g(s)=9{,}93+0{,}10s-0{,}0364s^2$ to ganger.
:::

::: {.reading-step title="Gå i dybden · To diagonaler i en plate"}
Høyden måles i mm og avstanden i m. La $f_{xx}=2$, $f_{yy}=4$ og $f_{xy}=f_{yx}=3$ i mm/m². Begge aksesnittene krummer oppover. Gjelder det også på skrå?

- Mot nordøst har enhetsvektoren to like komponenter $1/\sqrt2$. Den andrederiverte blir $(2+2\cdot3+4)/2=6$ mm/m².
- Mot sørøst skifter én komponent fortegn. Vi får $(2-2\cdot3+4)/2=0$ mm/m². Her avgjør ikke andrederiverten hvilken vei profilen bøyer av.

Øk begge blandede deriverte fra 3 til 4. Da blir svarene $14/2=7$ og $-2/2=-1$ mm/m². Nå kan du se motsatt krumning selv om aksesnittene er uendret.
:::
