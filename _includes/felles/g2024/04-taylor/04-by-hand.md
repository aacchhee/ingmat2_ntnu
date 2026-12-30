### Fra anslag til feilgrense

Begynn med en tangent til en kurve. Undersøk så hvor stor feilen kan bli. I de tre siste oppgavene skal du bruke samme idé på flater.

Bruk papir til mellomregningene og **Sjekk** til å prøve svarene. Du kan skrive brøker som `3/8`, potenser som `x^2` og produkter som `2*x`. Bruk punktum i desimaltall. Skriv bare tallet eller uttrykket som mangler i hvert felt.

#### 1. En kvadratrot nær et kvadrattall

```{.math-exercise}
#| label: felles-taylor-nearby-square
#| field-labels: Utviklingspunkt, Steg, Stigningstall, Anslag for kvadratroten
#| partial-credit: true
Du skal anslå $\sqrt{53}$ med tangenten til $f(x)=\sqrt{x}$. Velg det kvadrattallet som ligger nærmest 53 som utviklingspunkt. Finn steget, stigningstallet og anslaget fra tangenten.
$x_0=$ _[49] og $h=53-x_0=$ _[4]
$f'(x_0)=$ _[1/14]
$P_1(53)=$ _[51/7]
```

Hvilken vei tror du anslaget bommer? Kvadrer svaret og sammenlign med 53.

#### 2. Tre derivasjoner og ett polynom

```{.math-exercise}
#| label: felles-taylor-sine-chain
#| vars: x
#| field-labels: Førstederivert i null, Andrederivert i null, Tredjederivert i null, Taylorpolynom
#| partial-credit: true
La $f(x)=\sin(2x)$, der vinkelen er i radianer. Finn de tre første deriverte ved $x=0$ og Taylorpolynomet av orden 3 rundt $x_0=0$.
$f'(0)=$ _[2]
$f''(0)=$ _[0]
$f^{(3)}(0)=$ _[-8]
$P_3(x)=$ __[2*x-4*x**3/3]
```

#### 3. To anslag på hver sin side

```{.math-exercise}
#| label: felles-taylor-exponential-bracket
#| vars: x
#| field-labels: Taylorpolynom av tredje orden, Nedre grense, Øvre grense
#| partial-credit: true
For $f(x)=e^{-x}$ er Taylorpolynomet av andre orden rundt $x_0=0$ gitt ved $P_2(x)=1-x+x^2/2$. Legg til tredjegradsleddet.
$P_3(x)=$ __[1-x+x**2/2-x**3/6]
I $x=1/2$ ligger funksjonsverdien mellom $P_2(1/2)$ og $P_3(1/2)$. Regn ut begge og plasser dem i riktig rekkefølge.
_[29/48] $<e^{-1/2}<$ _[5/8]
```

Bruk fortegnene til de tredje- og fjerdederiverte for å forklare hvorfor de to anslagene ligger på hver sin side.

#### 4. Samme polynom, to feilgrenser

```{.math-exercise}
#| label: felles-taylor-sine-two-bounds
#| field-labels: Grense med andrederivert, Grense med tredjederivert
#| partial-credit: true
Vi anslår $f(x)=\sin x$ med $x$ når $\lvert x\rvert\le 1/2$ radian. Både $P_1(x)$ og $P_2(x)$ rundt null er lik $x$.
Finn to grenser for den absolutte feilen. Bruk den oppgitte øvre grensen for absoluttverdien av hver derivert som $M$.
Bruk først $\lvert f''(x)\rvert=\lvert\sin x\rvert\le 1/2$ og sett inn det største mulige steget i $M\lvert x\rvert^2/2!$.
$\lvert R_2(x)\rvert\le$ _[1/16]
Bruk så $\lvert f^{(3)}(x)\rvert=\lvert\cos x\rvert\le1$ og samme steglengde i $M\lvert x\rvert^3/3!$.
$\lvert R_3(x)\rvert\le$ _[1/48]
```

Hvilken av grensene lar deg garantere en feil på under $0{,}03$?

#### 5. Hvor stor er en terning?

```{.math-exercise}
#| label: felles-taylor-cube-root-bound
#| field-labels: Lineært anslag, Største absoluttverdi av andrederivert, Feilgrense
#| partial-credit: true
En terning har volum 10 liter, altså $10\ \mathrm{dm}^3$. Sidelengden i desimeter er $\sqrt[3]{10}$. Bruk $f(x)=x^{1/3}$ rundt $x_0=8$.
$f(8)=2$ og $f'(8)=1/12$. Hvilken sidelengde gir tangenten?
$P_1(10)=$ _[13/6] dm
For $8\le t\le 10$ er $f''(t)=-2/(9t^{5/3})$. Finn største verdi av $\lvert f''(t)\rvert$ på intervallet.
$M=$ _[1/144]
Sett inn $M$ og steget $h=10-8$ i feilgrensen $Mh^2/2$ for tangenten.
$\lvert R_2(10)\rvert\le$ _[1/72] dm
```

Er siden lengre eller kortere enn anslaget tilsier? Bruk fortegnet til $f''$.

#### 6. Anslå høyden på en kuppel

```{.math-exercise}
#| label: felles-taylor-dome-plane
#| vars: x, y
#| field-labels: Tangentplan, Høyde fra tangentplanet
#| partial-credit: true
En kuppel har høyde $f(x,y)=\sqrt{12-x^2-2y^2}$. Alle lengder er i meter. Start i $(1,1)$ der høyden er 3 m.
Finn først de to stigningstallene på papiret. Skriv så høyden i tangentplanet som et uttrykk i $x$ og $y$.
$z=$ ___[3-(x-1)/3-2*(y-1)/3]
Gå så $0{,}2$ m i positiv $x$-retning og $0{,}3$ m i negativ $y$-retning. Hvilken høyde gir planet?
$P_1(1{,}2\,;\,0{,}7)=$ _[47/15] m
```

#### 7. Når treffer andre orden helt?

```{.math-exercise}
#| label: felles-taylor-square-gradient
#| field-labels: Første komponent i gradienten, Andre komponent i gradienten, Andrederivert i x, Blandet derivert xy, Blandet derivert yx, Andrederivert i y, Restledd
#| partial-credit: true
La $f(x,y)=(2x+3y)^2$. Finn gradienten og hessematrisen i $p=(1,-1)$. Bruk rekkefølgen $x,y$ både i vektoren og i matrisen.
$\nabla f(p)=$ vec[-4,-6]
$H_f(p)=$ mat[8,12;12,18]
Lag Taylorpolynomet $P_2$ av andre orden rundt $p$ på papiret. Hva står igjen når du trekker polynomet fra funksjonen?
$R_3(x,y)=$ _[0]
```

#### 8. To variabler med et blandet ledd

```{.math-exercise}
#| label: felles-taylor-product-polynomial
#| vars: x, y
#| field-labels: Tangentplan, Blandet derivert, Taylorpolynom av andre orden
#| partial-credit: true
Finn Taylorpolynomet av andre orden til $f(x,y)=x e^y$ rundt $p=(2,0)$. Stegene er $x-2$ og $y$.
Start med tangentplanet.
$P_1(x,y)=$ __[x+2*y]
Deriver først i $x$, så i $y$.
$f_{xy}(2,0)=$ _[1]
Finn også $f_{xx}(2,0)$ og $f_{yy}(2,0)$ på papiret. Sett sammen alle leddene.
$P_2(x,y)=$ ___[x+2*y+(x-2)*y+y**2]
```

Hold $x=2$ fast og sammenlign $P_2(2,y)$ med Taylorpolynomet av andre orden til $2e^y$ rundt null. Hvorfor skal de stemme overens? Prøv også å sette $y=0$ i både $f$, $P_1$ og $P_2$.
