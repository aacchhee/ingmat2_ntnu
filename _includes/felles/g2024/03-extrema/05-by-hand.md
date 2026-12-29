### Fra et enkelt punkt til et helt område

Bruk papir og blyant. Skriv mellomregningene så du kan se hvilket trinn du vil prøve om igjen. Fyll ut feltene og trykk **Sjekk**. Du kan skrive en brøk som `1/2`, en potens som `x^2` og et produkt som `2*x`. Bruk punktum i desimaltall.

#### 1. Punkt eller høyde?

Begynn med å regne ut $h_x$ og $h_y$. Løs deretter begge ligningene $h_x=0$ og $h_y=0$. Forklar på papiret hvorfor punktet er en topp.

```{.math-exercise}
#| label: felles-extrema-hilltop
#| partial-credit: true
#| field-labels: Toppens x-koordinat i meter, Toppens y-koordinat i meter, Høyde i meter
En haug har høyden $h(x,y)=8-x^2-2y^2+6x-4y$. Alle mål er i meter.
Hvor ligger toppen, og hvor høy er den?
$x=$ _[3] m og $y=$ _[-1] m
Høyden på toppen er _[19] m.
```

#### 2. Ett ledd for hver variabel

Del $f(x,y)=x^3-12x+(y-1)^2$ i to deler. Første del avhenger bare av $x$, den andre bare av $y$. Husk begge mulighetene når du løser en ligning på formen $x^2=k$ med $k>0$.

```{.math-exercise}
#| label: felles-extrema-separate-terms
#| partial-credit: true
#| field-labels: Felles y-koordinat, x i bunnpunktet, x i sadelpunktet
Finn begge de stasjonære punktene til $f(x,y)=x^3-12x+(y-1)^2$. Bruk fortegnene til $f_{xx}$ og $f_{yy}$ for å skille dem.
Begge har $y=$ _[1].
I det lokale bunnpunktet er $x=$ _[2].
I sadelpunktet er $x=$ _[-2].
```

#### 3. Regn på to måter

For $f(x,y)=x^2+4xy+y^2$ er origo et stasjonært punkt. Bruk først determinanten for å avgjøre typen. Finn så egenverdiene. Trekk $\lambda$ fra begge tallene på hoveddiagonalen og sett den nye determinanten lik null. Gir de to metodene samme konklusjon?

```{.math-exercise}
#| label: felles-extrema-two-methods
#| partial-credit: true
#| field-labels: fxx, fxy, fyx, fyy, Determinant, Minste egenverdi, Største egenverdi
Finn hessematrisen $H$ til $f(x,y)=x^2+4xy+y^2$ i origo. Regn ut determinanten $\Delta$ og begge egenverdiene til $H$.
$H=$ mat[2,4;4,2]
$\Delta=$ _[-12]
Minste egenverdi er _[-2].
Største egenverdi er _[6].
```

#### 4. Tre stasjonære punkter

Kontroller først at gradienten er null i hvert av de tre punktene. Bruk så [andrederivertstesten](#second-derivative-test). Regn ut $\Delta$ på nytt for hvert punkt.

```{.math-exercise}
#| label: felles-extrema-quartic-peaks
#| partial-credit: true
#| mode: string_ci
#| field-labels: Type i venstre punkt, Type i origo, Type i høyre punkt
Hva slags stasjonære punkter har $f(x,y)=-2x^4+4xy-y^2$? Skriv **topp**, **bunn** eller **sadel** i hvert felt.
I $(-1,-2)$ finner vi en _[topp].
I $(0,0)$ finner vi en _[sadel].
I $(1,2)$ finner vi en _[topp].
```

#### 5. Et område med en skrå side

Nå skal vi finne ekstremalverdier på et helt område. Tegn trekanten og undersøk først det indre. Gå så rundt kanten. Langs to av sidene kan du sette $y=0$ eller $x=1$. På den skrå siden varierer begge koordinatene.

```{.math-exercise}
#| label: felles-extrema-triangle
#| partial-credit: true
#| vars: x
#| field-labels: Uttrykk på skrå side, Minste verdi i trekanten, Største verdi i trekanten
Finn minste og største verdi av $f(x,y)=x^2-2xy+x+y$ på trekanten med hjørner $(-1,0)$, $(1,0)$ og $(1,2)$. Hele kanten er med.
Skriv først funksjonen langs den skrå siden $y=x+1$ som et uttrykk i $x$.
$f(x,x+1)=$ __[1-x**2].
Sammenlign alle kandidatene i det indre og på kanten. Husk hjørnene.
Minste verdi er _[-1/4].
Største verdi er _[2].
```

#### 6. Sadel inne i en skive

I [3.2](#hessian) fant vi en sadel i origo for $f(x,y)=x^2+3xy+y^2$. Det er det eneste stasjonære punktet. Nå begrenser vi oss til skiven $x^2+y^2\leq 1$. På randen er $f=1+3xy$.

For å finne grensene for produktet $xy$ kan du bruke at både $(x-y)^2$ og $(x+y)^2$ er minst null. Gang ut parentesene og sett $x^2+y^2=1$. Hvilket kvadrat er null på linjen $y=x$? Hva med $y=-x$?

```{.math-exercise}
#| label: felles-extrema-unit-disk
#| partial-credit: true
#| field-labels: Minste produkt, Største produkt, Minste funksjonsverdi, Største funksjonsverdi
På sirkelen $x^2+y^2=1$ varierer $xy$ fra _[-1/2] til _[1/2].
Finn så ekstremalverdiene til $f(x,y)=x^2+3xy+y^2$ på hele skiven $x^2+y^2\le 1$.
Minste verdi er _[-1/2].
Største verdi er _[5/2].
```

#### 7. Hvor er signalet sterkest?

Som i [oppgaven om sensoren](#three-settings) kan du bruke kvadratet av avstanden til et punkt. Jo større eksponenten er, desto større er signalstyrken. Se nøye på minustegnet foran parentesen.

```{.math-exercise}
#| label: felles-extrema-signal
#| partial-credit: true
#| field-labels: x-koordinat, y-koordinat, z-koordinat, Største signalstyrke
En modell gir signalstyrken $S(x,y,z)=12e^{-((x-2)^2+(y-4)^2+(z-1)^2)}$ i relative enheter.
Hvor er signalet sterkest når du kan velge $x$, $y$ og $z$ fritt?
$x=$ _[2], $y=$ _[4] og $z=$ _[1]
Største signalstyrke er _[12].
```

#### 8. Hvordan henger koordinatene i minimumspunktene sammen?

Studer $f(x,y,z)=3(x-2y)^4+3z^2$. Hvilket fortegn kan hvert ledd ha? Finn alle punkter der begge leddene blir null. Vis på papiret at også $f_x$, $f_y$ og $f_z$ er null i disse punktene.

```{.math-exercise}
#| label: felles-extrema-minimum-line
#| partial-credit: true
#| vars: t
#| field-labels: y som funksjon av t, z på linjen, Minste verdi, y når x er 1
Minimumspunktene til $f(x,y,z)=3(x-2y)^4+3z^2$ danner en rett linje. Sett $x=t$, der $t$ kan være et hvilket som helst reelt tall.
Langs linjen er $y=$ _[t/2] og $z=$ _[0].
Minste verdi av $f$ er _[0].
I punktet på linjen der $x=1$, er $y=$ _[1/2].
```
