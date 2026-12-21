### Hold én koordinat fast {#coordinate-directions}

Du står i $P=(1,1)$ og ser mot øst. Legger du linjalen rett øst på kartet, følger hele linjalen streken $y=1$. Langs den streken er høyden

$$
h(x,1)=10-0{,}03x^2-0{,}04\cdot 1^2
      =9{,}96-0{,}03x^2.
$$

Her kan $x$ variere fritt. Deriverer vi med hensyn på $x$, får vi $-0{,}06x$. Setter vi så inn $x=1$, får vi $-0{,}06$. Det er de samme $-6\,\%$ som i [høydeprofilen](#east-profile).

Hva om vi skal gjøre dette på hver eneste østgående vei på kartet? Vi kan beholde bokstaven $y$ og behandle den som et fast tall. Det spiller ingen rolle om det faste tallet er 1, 2 eller 17. Når vi endrer $x$, står leddet $-0{,}04y^2$ helt stille.

Vi kaller resultatet den **partiellderiverte med hensyn på $x$**. Vi skriver $h_x$ eller $\frac{\partial h}{\partial x}$. Symbolet $\partial$ minner oss om at vi lar én variabel endre seg om gangen.

Vi kan også gå nordover. Da holder vi $x$ fast. De to partiellderiverte av $h(x,y)=10-0{,}03x^2-0{,}04y^2$ er nettopp de retningsderiverte i de to positive akseretningene.

| Hvilken vei? | Hva holder vi fast? | Stigning |
|---|---|---|
| Øst, $(1,0)$ | $y$ | $h_x=-0{,}06x$ |
| Nord, $(0,1)$ | $x$ | $h_y=-0{,}08y$ |

Her er $h_x$ og $h_y$ **funksjoner**. Først når vi velger et punkt, får vi to tall. Prøv et punkt på den andre siden av toppen.

```{.math-exercise}
#| label: felles-partials-other-side
#| partial-credit: true
#| field-labels: Stigning mot øst i prosent, Stigning mot nord i prosent
Du står i $(-2,1)$. Hva er stigningen i prosent i de to retningene? Ta med fortegnet.
Mot øst _[12] %
Mot nord _[-8] %
```

### Hva betyr «hold fast» i et produkt?

Et rektangel har bredde $x$ meter og lengde $y$ meter. Øk bredden med én meter. Den ekstra stripen får areal $1\cdot y$ kvadratmeter. Øker du i stedet lengden med én meter, får du en stripe med areal $x$ kvadratmeter.

For $A(x,y)=xy$ har vi altså

$$
A_x=y,\qquad A_y=x.
$$

Legg merke til forskjellen mellom $x+y$ og $xy$. Når vi deriverer med hensyn på $x$, faller **leddet** $y$ i summen bort. **Faktoren** $y$ i produktet blir med videre. Setter du $y=7$ først, ser du forskjellen mellom å derivere $x+7$ og $7x$.

Prøv det samme med $f(x,y)=x^2y$. Holder vi $y$ fast, får vi $y$ ganger den deriverte av $x^2$. Holder vi $x$ fast, har vi et fast tall $x^2$ ganger $y$. Dermed er

$$
f_x=2xy,\qquad f_y=x^2.
$$

```{.math-exercise}
#| label: felles-partials-power-product
#| partial-credit: true
#| vars: x, y
#| field-labels: Derivert med hensyn på x, Derivert med hensyn på y
La $p(x,y)=x^3y^2$. Skriv uttrykk med `*` for gange og `^` for potens.
$p_x(x,y)=$ __[3*x**2*y**2]
$p_y(x,y)=$ __[2*x**3*y]
```

### Sjekk stigningen med to målinger

Hvis du bare kjenner noen få høyder, kan du likevel anslå stigningen. Mål like langt på hver side av punktet. Er avstanden til hver side $\delta$, er det **$2\delta$ mellom målingene**. Vi får da

$$
f_x(x,y)\approx \frac{f(x+\delta,y)-f(x-\delta,y)}{2\delta}.
$$

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
Vi bruker `d` for $\delta$ i koden. For $f(x,y)=x^3y^2$ fant vi

$$
f_x(1,2)=3\cdot1^2\cdot2^2=12.
$$

Hvilket steg tror du gir det minste avviket fra 12? Les av størrelsen på steget i første kolonne og anslaget i andre kolonne.
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-partials-slope-estimate
def f(x, y):
    return x**3*y**2

x, y = 1, 2
for d in [0.1, 0.01, 0.001]:
    hoyre = f(x + d, y)
    venstre = f(x - d, y)
    print(d, (hoyre - venstre)/(2*d))
```
:::
:::::

Endre bare fortegnet til `y`, slik at linjen blir `x, y = 1, -2`. Hvorfor blir svarene de samme? Hvilken forskjell ville du ventet om vi hadde målt i $y$-retningen?

### Når en funksjon ligger inni en annen

I $q(x,y)=\sin(xy)$ ligger produktet $xy$ inni sinus. Her trenger vi kjerneregelen for én variabel. Først deriverer vi sinus og beholder innholdet. Deretter ganger vi med den deriverte av innholdet. Vi fant nettopp de to deriverte av $xy$,

$$
q_x=\cos(xy)\cdot y,\qquad q_y=\cos(xy)\cdot x.
$$

Hvilken vei forandrer $q$ seg hvis vi står i $(1,0)$? Setter vi inn tallene, får vi $q_x(1,0)=0$ og $q_y(1,0)=1$. Vi kan kontrollere dette direkte. Langs $y=0$ er $\sin(x\cdot 0)$ alltid null. Langs $x=1$ får vi den vanlige sinuskurven, som har stigning 1 i origo.
