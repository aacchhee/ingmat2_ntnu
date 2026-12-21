### Fra kart til regnestykke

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
På kartet står to stolper i $A=(2,9)$ og $B=(8,1)$. Hver rute er én meter. Du går fra $A$ rett mot $B$.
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
La $f(x,y)=2\sin(3xy)$. Vi står i $P=(1,0)$. Husk at $\cos 0=1$.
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
En temperaturmåler viser en økning på 3 °C/m rett østover. I retningen $(3/5,4/5)$ er økningen 5 °C/m. Begge målingene gjelder det samme punktet. Temperaturen er en glatt funksjon av posisjonen.
Finn gradienten ved å bruke at stigningen er skalarproduktet av gradienten og enhetsvektoren.
$\nabla T=$ vec[3,4] °C/m
Hva er den største temperaturøkningen per meter i dette punktet? _[5] °C/m
```

#### 6. Et tangentplan på verkstedet

```{.math-exercise}
#| label: felles-partials-hand-sheet-plane
#| partial-credit: true
#| vars: x, y
#| field-labels: Høyde i punktet, Ligning for høyden i tangentplanet, Anslått endring i millimeter
En plate har overflate $z=f(x,y)=x^2/4+y^2$. Alle tre koordinatene er i centimeter. Vi skal legge en plan brikke mot platen ved $P=(2,1)$.
$f(P)=$ _[2] cm
Høyden i tangentplanet er $f(P)+f_x(P)(x-2)+f_y(P)(y-1)$. Sett inn tall og skriv et uttrykk for høyden.
$z=$ __[x+2*y-2]
Hvor mye høyere ligger brikken når vi flytter oss $0{,}1$ cm i positiv $x$-retning og $0{,}2$ cm i positiv $y$-retning? _[5] mm
```

#### 7. Fire andrederiverte

```{.math-exercise}
#| label: felles-partials-hand-cross-terms
#| partial-credit: true
La $f(x,y)=x^3y+2xy^2$. Finn de fire andrederiverte før du setter inn $x=1$ og $y=-1$. Kontroller at de to blandede deriverte gir samme verdi.
$H_f(1,-1)=$ mat[-6,-1;-1,4]
```

#### 8. Varmelikningen på en plate

```{.math-exercise}
#| label: felles-partials-hand-cooling-plate
#| partial-credit: true
#| field-labels: Faktor for tidsderivert, Faktor for andrederivert i x, Faktor for andrederivert i y, Konstant i varmelikningen
På en metallplate varierer temperaturen med sted og tid etter modellen
$$u(x,y,t)=5e^{-6t}\sin(2(x+y)).$$
Ta én variabel om gangen. Hver av de tre deriverte under kan skrives som et tall ganger $u$. Finn tallene.
$u_t=$ _[-6] $\cdot u$
$u_{xx}=$ _[-4] $\cdot u$
$u_{yy}=$ _[-4] $\cdot u$
Hvilken konstant $c$ gjør at modellen oppfyller varmelikningen $u_t=c(u_{xx}+u_{yy})$ overalt?
$c=$ _[3/4]
```
