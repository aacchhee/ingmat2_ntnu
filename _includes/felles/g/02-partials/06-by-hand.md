### Fra kart til regnestykke

Start med avstand og stigning på en rampe. Bruk så de samme ideene til å finne retninger på et kart og endringer i høyde og temperatur.

Regn på papir først. Tenk gjennom fortegn og enheter før du trykker **Sjekk**. I svarfeltene kan du skrive `3/5` for en brøk, `2*x` for et produkt, `x^2` for en potens og `sqrt(5)` for $\sqrt{5}$.

#### 1. Den siste meteren

```{.math-exercise}
#| label: felles-partials-hand-ramp-profile
#| partial-credit: true
#| field-labels: Gjennomsnittlig stigning i prosent, Stigning ved tre meter i prosent
En rampe har høydeprofil $g(s)=2+0{,}08s-0{,}01s^2$ for $0\le s\le 4$. Både høyden og den vannrette avstanden $s$ måles i meter.
Hva er gjennomsnittlig stigning på den siste meteren, fra $s=3$ til $s=4$? _[1] %
Hva er stigningen akkurat der den siste meteren begynner, ved $s=3$? _[2] %
```

#### 2. Fra stolpe til stolpe

```{.math-exercise}
#| label: felles-partials-hand-pole-path
#| partial-credit: true
#| vecdir: row
#| field-labels: Avstand, Endring i x per meter, Endring i y per meter, x etter fem meter, y etter fem meter
På et kart står to stolper i $A=(2,9)$ og $B=(8,1)$. Begge koordinatene er i meter. Du går fra $A$ rett mot $B$. Skriv $x$ først i begge tallparene.
Vannrett avstand mellom stolpene er _[10] m.
Enhetsvektoren fra $A$ mot $B$ er vec[3/5,-4/5].
Etter fem meter på kartet står du i punktet vec[5,5].
```

#### 3. Finn uttrykket før du setter inn tall

```{.math-exercise}
#| label: felles-partials-hand-polynomial-gradient
#| partial-credit: true
#| vars: x, y
#| vecdir: row
#| field-labels: Partiell x, Partiell y, Første komponent i gradienten, Andre komponent i gradienten
La $f(x,y)=2x^4y^3+y-5x+7$. Deriver med hensyn på én variabel om gangen.
$f_x(x,y)=$ __[8*x**3*y**3-5]
$f_y(x,y)=$ __[6*x**4*y**2+1]
Finn så gradienten i punktet $(1,1)$.
$\nabla f(1,1)=$ vec[3,7]
```

#### 4. Samme punkt, to gangretninger

```{.math-exercise}
#| label: felles-partials-hand-sine-compass
#| partial-credit: true
#| vecdir: row
#| field-labels: Stigning langs x, Stigning langs y, Stigning langs pilen, Stigning på returen
Et terreng har høyde $f(x,y)=2\sin(3xy)$ med vinkelen i radianer. Finn først gradienten i $P=(1,0)$.
$\nabla f(P)=$ vec[0,6]
Pilen $\vec v=(12,5)$ peker i gangretningen. Hva er stigningen per lengdeenhet i denne retningen? _[30/13]
Hva er stigningen i motsatt retning fra samme punkt? _[-30/13]
```

#### 5. Kan du finne gradienten fra to målinger?

```{.math-exercise}
#| label: felles-partials-hand-probe-readings
#| partial-credit: true
#| vecdir: row
#| field-labels: Temperaturendring mot øst, Temperaturendring mot nord, Største temperaturøkning per meter
Temperaturen $T(x,y)$ er en glatt funksjon av posisjonen. Vi måler $x$ mot øst og $y$ mot nord i meter.
I ett punkt øker temperaturen med 3 °C/m mot øst og med 5 °C/m i retningen $(3/5,4/5)$.
Finn gradienten i dette punktet. Skriv temperaturendringen per meter mot øst først og mot nord sist.
$\nabla T=$ vec[3,4] °C/m
Hva er den største temperaturøkningen per meter i dette punktet? _[5] °C/m
```

#### 6. Et tangentplan på verkstedet

```{.math-exercise}
#| label: felles-partials-hand-sheet-plane
#| partial-credit: true
#| vars: x, y
#| field-labels: Høyde i punktet, Høyde i tangentplanet, Høydeendring i millimeter
En buet plate har overflate $z=f(x,y)=x^2/4+y^2$. Alle tre koordinatene er i centimeter. Vi skal legge en plan brikke mot platen ved $P=(2,1)$.
$f(P)=$ _[2] cm
Brikken ligger i tangentplanet med høyde $f(P)+f_x(P)(x-2)+f_y(P)(y-1)$. Skriv høyden i centimeter som et uttrykk i $x$ og $y$.
$z=$ __[x+2*y-2]
Fra $P$ flytter vi oss $0{,}1$ cm i positiv $x$-retning og $0{,}2$ cm i positiv $y$-retning. Hvor mye høyere ligger brikken der enn ved $P$? _[5] mm
```

#### 7. Fire andrederiverte

```{.math-exercise}
#| label: felles-partials-hand-cross-terms
#| partial-credit: true
La $f(x,y)=x^3y+2xy^2$. Finn hessematrisen i $(1,-1)$. Bruk rekkefølgen $x,y$ for både rader og kolonner. Kontroller at de to blandede deriverte gir samme verdi.
$H_f(1,-1)=$ mat[-6,-1;-1,4]
```

#### 8. Varmelikningen på en plate

```{.math-exercise}
#| label: felles-partials-hand-cooling-plate
#| partial-credit: true
#| field-labels: Faktor for tidsderivert, Faktor for andrederivert i x, Faktor for andrederivert i y, Konstant i varmelikningen
Når varme sprer seg i en metallplate, kan vi knytte temperaturendringen over tid til de andrederiverte langs platen.
La $x$ og $y$ være avstander i meter og $t$ tiden i sekunder. Temperaturen i °C er gitt ved modellen
$$u(x,y,t)=5e^{-6t}\sin(2(x+y)).$$
Hver av de tre deriverte under kan skrives som et tall ganger $u$. Finn tallene.
$u_t=$ _[-6] $\cdot u$
$u_{xx}=$ _[-4] $\cdot u$
$u_{yy}=$ _[-4] $\cdot u$
Hvilken konstant $c$ gjør at modellen oppfyller varmelikningen $u_t=c(u_{xx}+u_{yy})$ overalt?
$c=$ _[3/4] $\mathrm{m^2/s}$
```
