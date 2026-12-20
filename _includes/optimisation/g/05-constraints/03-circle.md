### Vi leter etter både korteste og lengste avstand

Nå ligger hytta i $(1,2)$ og en sti følger enhetssirkelen $x^2+y^2=1$. Vi velger

$$
\begin{aligned}
f(x,y)&=(x-1)^2+(y-2)^2,\\
g(x,y)&=x^2+y^2-1.
\end{aligned}
$$

Sirkelen er lukket og begrenset. Siden $f$ er kontinuerlig, finnes både største og minste verdi. Gradienten $(2x,2y)^T$ til $g$ er aldri null på sirkelen. Lagranges metode gir etter divisjon med 2

$$
x-1=\lambda x,\qquad y-2=\lambda y.
$$

Dermed er $(1-\lambda)x=1$ og $(1-\lambda)y=2$. Vi kan utelukke $\lambda=1$ fra første ligning. Nå ser vi at $y=2x$. Setter vi dette inn i sirkelkravet, får vi $5x^2=1$. Begge fortegn er mulige.

### Regn ut avstanden uten avrunding

På sirkelen har vi $x^2+y^2=1$. Ganger vi ut kvadratene i målfunksjonen, får vi derfor

$$
\begin{aligned}
f &= x^2+y^2-2x-4y+5\\
  &=6-2x-4y.
\end{aligned}
$$

I de to kandidatene er $y=2x$, så $f=6-10x$. Med $x=1/\sqrt5$ blir dette $6-2\sqrt5=(\sqrt5-1)^2$. Med $x=-1/\sqrt5$ får vi $6+2\sqrt5=(\sqrt5+1)^2$. Nå gjenstår det å ta kvadratroten.

### Sammenlign de to punktene

```{.pyodide-python}
#| label: optimisation-constraints-circle-candidates
import math

for x in [1/math.sqrt(5), -1/math.sqrt(5)]:
    y = 2*x
    avstand = math.sqrt((x-1)**2 + (y-2)**2)
    print("Punkt:", round(x, 3), round(y, 3))
    print("Avstand i km:", round(avstand, 3))
```

Punktet $(1,2)/\sqrt 5$ ligger på siden av sirkelen som vender mot hytta. Avstanden er $\sqrt5-1$. Punktet på motsatt side har avstand $\sqrt5+1$. Begge punktene oppfyller gradientligningene. Først når vi sammenligner avstandene, kan vi velge riktig punkt.
