### Fra et punkt til et kart

Regn på papir først. Tegn en liten skisse når du skal finne formen på en kurve. Skriv bare svaret i hvert felt og velg **Sjekk**. Du kan skrive både `x^2` og `x**2` for $x^2$. Se [hvordan du skriver brøker, røtter og andre uttrykk](guide-00-python.qmd#math-answers). Alle oppgavene kan løses hver for seg.

#### 1. To steder på en prøveplate

```{.math-exercise}
#| label: felles-surfaces-hand-probe
#| field-labels: Temperatur i A, Temperatur i B, Endring fra A til B
#| partial-credit: true
En modell gir temperaturen i °C som $T(x,y)=30-x^2+2y$. Punktene er $A=(-2,1)$ og $B=(1,-2)$.
Hvilken temperatur gir modellen i $A$? _[28] °C.
Hvilken temperatur gir modellen i $B$? _[25] °C.
Finn endringen når vi går fra $A$ til $B$. Ta med fortegnet. _[-3] °C.
```

#### 2. Hvilke punkter er tillatt?

For hvert punkt kan du starte med å regne ut tallet under rottegnet. På tastaturet velger du et kort med mellomromstasten, flytter det med piltastene og slipper det med mellomromstasten.

```{.math-exercise}
#| label: felles-surfaces-hand-domain
#| partial-credit: true
Sorter punktene for funksjonen $q(x,y)=y/\sqrt{x-y^2}$. Legg hvert punkt der det hører hjemme.

::: {.parsons #domain columns="Tillatt|Deling på null|Rot av negativt tall"}
- a: $(4,-2)$
- b: $(2,-1)$
- c: $(-1,0)$
- d: $(0,0)$
- e: $(3,2)$
- f: $(5,2)$
:::
#| answer: {Tillatt: [b, f], "Deling på null": [a, d], "Rot av negativt tall": [c, e]}
```

#### 3. Hvor går målespissen?

```{.math-exercise}
#| label: felles-surfaces-hand-probe-path
#| vars: t
#| field-labels: Høyde som funksjon av tid, Høyde etter to sekunder
#| partial-credit: true
Målespissen følger flaten $z=x^2+2y$. Sett ovenfra er banen gitt ved $x=1-t$ og $y=2t$. Vi måler tid i sekunder og avstander i cm.
Sett begge uttrykkene inn i høydeformelen. Skriv et uttrykk med bare $t$.
$z=$ __[(1-t)**2+4*t]
Hvor høyt er spissen etter 2 sekunder? _[9] cm.
```

#### 4. Finn flaten fra en parabel og en stigning

```{.math-exercise}
#| label: felles-surfaces-hand-choose-surface
#| vars: x, y
#| field-labels: Uttrykk for høyden, Høyde i kontrollpunktet
#| partial-credit: true
Når $y=0$, følger flaten parabelen $z=x^2$. Hold $x$ fast. Da er snittet en rett linje, og høyden synker med 2 enheter for hver enhet du øker $y$. Dette gjelder for alle $x$.
Finn høyden som funksjon av $x$ og $y$.
$z=$ __[x**2-2*y]
Hva er $z$ når $(x,y)=(2,3)$? _[-2]
```

#### 5. Fra diameter til vannstand

```{.math-exercise}
#| label: felles-surfaces-hand-water-depth
#| field-labels: Radius, Første vannstand, Ny vannstand
#| partial-credit: true
Innsiden av en skål følger $z=(x^2+y^2)/4$. Vi måler alt i cm. Det er 4 cm tvers over vannflaten, gjennom midten.
Hva er radien? _[2] cm.
Hvor høyt står vannet over bunnen? _[1] cm.
Vi fyller på til diameteren er 6 cm. Finn den nye vannstanden. _[9/4] cm.
```

#### 6. Kart uten navn

Skisser nivået 1 for hver funksjon. Prøv å få $y$ alene eller å kjenne igjen ligningen for en sirkel. Bruk gjerne samme tastaturgrep som i oppgave 2.

```{.math-exercise}
#| label: felles-surfaces-hand-match-levels
#| partial-credit: true
Hvilken form får kurven $f(x,y)=1$? Sorter formlene etter formen.

::: {.parsons #shapes columns="Rett linje|Sirkel|Parabel"}
- a: $f(x,y)=x^2+y$
- b: $f(x,y)=x^2+y^2$
- c: $f(x,y)=2x-y$
- d: $f(x,y)=x+y-4$
- e: $f(x,y)=x-y^2$
- f: $f(x,y)=(x-2)^2+(y+1)^2$
:::
#| answer: {"Rett linje": [c, d], Sirkel: [b, f], Parabel: [a, e]}
```

#### 7. Når kvadrering skjuler et fortegn

Når vi kvadrerer, får $2$ og $-2$ samme kvadrat. Sjekk derfor fortegnet i den opprinnelige ligningen før du velger hvilken del av kurven som skal med.

```{.math-exercise}
#| label: felles-surfaces-hand-level-branch
#| vars: y
#| field-labels: Uttrykk for x, Verdi over aksen, Verdi under aksen
#| partial-credit: true
Finn nivået 1 for $q(x,y)=y/\sqrt{x-y^2}$ der $x>y^2$.
Start med $y=\sqrt{x-y^2}$. Kvadrer begge sider og løs for $x$.
$x=$ _[2*y**2]
Prøv to punkter på den nye kurven i den **opprinnelige** funksjonen.
$q(8,2)=$ _[1]
$q(8,-2)=$ _[-1]
```

Marker bare den delen av parabelen som gir nivået 1. Bruk en åpen ring ved origo. Forklar hvorfor origo er utelatt.

#### 8. Hvor ligger sirkelen? {#hand-circle}

Bruk kvadratsetningen $(x+c)^2=x^2+2cx+c^2$. Se gjerne på [et annet eksempel med et skjult kvadrat](#hidden-square).

```{.math-exercise}
#| label: felles-surfaces-hand-hidden-circle
#| field-labels: Tallet som må legges til, Sentrums x-koordinat, Sentrums y-koordinat, Radius
#| partial-credit: true
Finn nivået 1 for $g(x,y)=-4x/(x^2+y^2+1)$.
Gang med nevneren og samle leddene. Da får du $x^2+4x+y^2=-1$.
Hvilket tall må du legge til på begge sider for å få et fullstendig kvadrat i $x$? _[4]
Sammenlign med $(x-a)^2+(y-b)^2=r^2$.
Sentrum har $a=$ _[-2] og $b=$ _[0].
Radien er _[sqrt(3)].
```

Som en siste kontroll kan du se på fortegnet til $-4x$. På hvilken side av $y$-aksen må hele sirkelen ligge?
