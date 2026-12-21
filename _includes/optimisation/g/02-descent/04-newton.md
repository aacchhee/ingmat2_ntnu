### Bruk krumningen

En bratt bakke kan flate ut rett foran oss. Newtons metode bruker både helningen og hvor raskt helningen endrer seg. For en funksjon av én variabel leter vi etter et punkt med $f'(x)=0$.

Vi bruker tangenten til grafen til $f'$ i $x$. For en liten flytting $p$ gir den anslaget

$$
f'(x+p)\approx f'(x)+f''(x)p.
$$

Setter vi høyresiden lik null og løser for $p$, får vi for $f''(x)\ne0$

$$
p=-\frac{f'(x)}{f''(x)},\qquad x_{\text{ny}}=x+p.
$$

For $f(x)=(x-2)^2+5$ ved $x=3$ blir $p=-2/2=-1$. Vi lander i bunnen på ett steg. Hvordan går det på en kurve som endrer krumning?

Prøv $f(x)=x^4+x^2$. Den har bunn i null. Her er $f'(x)=4x^3+2x$ og $f''(x)=12x^2+2$. Fra $x=1$ gir første steg $1-6/14=4/7$.

```{.pyodide-python}
#| label: optimisation-descent-newton-one-variable
x = 1
for k in range(4):
    forste = 4*x**3 + 2*x
    andre = 12*x**2 + 2
    x = x - forste / andre
    print("Steg", k+1, "  x =", x)
```

Her må vi beregne helningen og krumningen på nytt etter hvert steg. Tangenten til $f'$ ga et anslag. For den første parabelen er $f'$ selv en rett linje, så tangenten traff nøyaktig.

### To små ligninger

Vi går tilbake til skålen $f(x,y)=(x-2)^2+(y+1)^2+5$. Vi vil flytte oss fra $(3,2)$ med $p_x$ langs den ene aksen og $p_y$ langs den andre. Setter vi begge partiellderiverte i det nye punktet lik null, får vi

$$
\begin{aligned}
2(3+p_x)-4&=0 \;\Rightarrow\; 2p_x=-2,\\
2(2+p_y)+2&=0 \;\Rightarrow\; 2p_y=-6.
\end{aligned}
$$

Dermed er flyttingen $(-1,-3)$. Prøv først skålen over. Sett så `vekt = 4` for å bruke den smalere dalen fra forrige fane. Hva skjer med steget?

```{.pyodide-python}
#| label: optimisation-descent-newton-two-variables
x, y = 3, 2
vekt = 1
gx, gy = 2*(x-2), 2*vekt*(y+1)
px = -gx / 2
py = -gy / (2*vekt)
x = x + px
y = y + py
print("Nytt punkt", x, y)
print("Høyde", (x-2)**2 + vekt*(y+1)**2 + 5)
```

Begge forsøk gir $(2,-1)$ med verdi 5. I den smale dalen blir den andre ligningen $8p_y=-24$. Både helningen og krumningen i $y$-retningen blir fire ganger så store. Forholdet mellom dem er uendret.

### Når koordinatene påvirker hverandre

Hvis funksjonen har et ledd som $xy$, vil helningen i én retning også avhenge av den andre koordinaten. Vi bruker [lineær tilnærming](felles-04-taylor.qmd#tangent-plane) på hver komponent av gradienten. Anta at $f$ har kontinuerlige andrederiverte. For den første komponenten får vi

$$
f_x(x+p_x,y+p_y)\approx f_x+f_{xx}p_x+f_{xy}p_y.
$$

Her er $f_{xy}$ den deriverte av $f_x$ med hensyn på $y$. Vi gjør det samme med $f_y$, setter begge tilnærmingene lik null og flytter konstantleddene over på høyre side. Da må vi løse de to Newton-ligningene sammen.

$$
\begin{aligned}
f_{xx}p_x+f_{xy}p_y&=-f_x,\\
f_{yx}p_x+f_{yy}p_y&=-f_y.
\end{aligned}
$$

Alle deriverte regnes ut i punktet der vi står. Tallene på venstre side er de fire andrederiverte i hessematrisen fra fellesmodulen. Vi får ett entydig steg når determinanten til matrisen er ulik null. I de to skålene var $f_{xy}=f_{yx}=0$. Derfor kunne vi løse én ligning om gangen.

### Et regnestykke med et blandet ledd

Prøv $f(x,y)=x^2+xy+y^2-4x-5y$. Vi starter i $(0,0)$. De partiellderiverte er $2x+y-4$ og $x+2y-5$. I startpunktet er de $-4$ og $-5$. Deriverer vi én gang til, får vi 2 i begge hovedretningene og 1 i de blandede leddene.

$$
\begin{aligned}
2p_x+p_y&=4,\\
p_x+2p_y&=5.
\end{aligned}
$$

Gang den første ligningen med 2 og trekk fra den andre. Da får vi $3p_x=3$, altså $p_x=1$. Den første ligningen gir $p_y=4-2=2$. Vi ender i $(1,2)$.

En kontroll er å sette $x=1+s$ og $y=2+t$. Når vi ganger ut, blir endringen fra verdien i $(1,2)$

$$
\begin{gathered}
s^2+st+t^2\\
=(s+t/2)^2+3t^2/4.
\end{gathered}
$$

Den er positiv for alle flyttinger unntatt $s=t=0$. Derfor fant vi faktisk bunnen.

### Kan Newton treffe et sadelpunkt?

Prøv $f(x,y)=x^2+y^2-3xy$. I origo er begge partiellderiverte null. For en start i $(1,1)$ blir Newtons ligninger $2p_x-3p_y=1$ og $-3p_x+2p_y=1$. Flyttingen $(-1,-1)$ oppfyller begge. Dermed havner vi i origo.

Undersøk hva som skjer langs de to linjene $y=x$ og $y=-x$ gjennom origo.

```{.pyodide-python}
#| label: optimisation-descent-newton-saddle
def f(x, y):
    return x**2 + y**2 - 3*x*y

for t in [-0.1, 0, 0.1]:
    print("t =", t, "  f(t,t) =", f(t, t), "  f(t,-t) =", f(t, -t))
```

Langs den første linjen er $f(t,t)=-t^2$. Langs den andre er $f(t,-t)=5t^2$. Vilkårlig nær origo finner vi både lavere og høyere verdier. Vi traff et **sadelpunkt**. Når du bruker Newton til å finne et stasjonært punkt, må du også avgjøre om det er et minimum.
