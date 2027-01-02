### Se til venstre og høyre

Vi holder tiden fast og ser på tre temperaturer.

| Sted | 0 cm | 1 cm | 2 cm |
|:---|---:|---:|---:|
| Temperatur (°C) | 60 | 30 | 20 |

Mellom de to ytterste punktene synker temperaturen 40 grader over 2 cm. Vi kan bruke stigningen på linjen mellom dem til å anslå $u_x$ i midten. Kall de tre verdiene $V$, $M$ og $H$ fra venstre mot høyre. Avstanden fra venstre til høyre er $2h$.

$$
u_x\approx\frac{H-V}{2h}.
$$

Dette kalles en **sentral differanse** fordi vi går like langt til begge sider av punktet. Vi beholder $V=60$, $M=30$ og $H=20$ på de samme stedene.

- Ved 0 cm har vi bare en nabo til høyre. En **foroverdifferanse** bruker $(M-V)/h$. Vi får $(30-60)/1=-30$ °C/cm.
- Ved 1 cm bruker vi $(H-M)/h$ for å se framover. Det gir $(20-30)/1=-10$ °C/cm. Ser vi i stedet mot venstre fra 1 cm, får vi **bakoverdifferansen** $(M-V)/h=-30$ °C/cm.

### Sammenlign tre stigningstall

```{.pyodide-python}
#| label: pde-grid-three-slopes
V, M, H = 60, 30, 20
h = 1
print("Til venstre:", (M-V)/h)
print("Til høyre:", (H-M)/h)
print("Over begge intervallene:", (H-V)/(2*h))
```

De to korte linjene har stigning $-30$ og $-10$ °C/cm. Den lange har stigning $-20$ °C/cm. Prøv å endre `M` til 40. Hvorfor endres bare de to første svarene?

### Hvilket anslag er best?

Når $u$ er glatt og $h$ er liten, blir feilen i forover- og bakoverdifferansen omtrent halvert når vi halverer $h$. De har **første ordens nøyaktighet**. Feilen i den sentrale differansen blir omtrent en firedel så stor. Den har **andre ordens nøyaktighet**. Derfor gir den vanligvis det beste anslaget.

::: {.reading-step title="Gå i dybden · Hvorfor blir feilen halvert eller firedelt?"}
La nå $V=u(x-h)$, $M=u(x)$ og $H=u(x+h)$. Når $u$ er glatt, gir [Taylors formel](felles-04-taylor.qmd#polynomials) om $x$ for forover- og bakoverdifferansen

$$
\begin{aligned}
\frac{H-M}{h}&=u'(x)+\frac{h}{2}u''(x)+\frac{h^2}{6}u'''(x)+\dots,\\
\frac{M-V}{h}&=u'(x)-\frac{h}{2}u''(x)+\frac{h^2}{6}u'''(x)+\dots
\end{aligned}
$$

Prikkene står for ledd med høyere potenser av $h$. Den sentrale differansen er gjennomsnittet av de to. Da faller leddene med $h$ bort, og vi får

$$
\frac{H-V}{2h}=u'(x)+\frac{h^2}{6}u'''(x)+\dots
$$

Vi prøver med $u(x)=x^3$. Da er den nøyaktige verdien $u'(1)=3$.

```{.pyodide-python}
#| label: pde-grid-slope-accuracy
def tredjegrad(x):
    return x**3

x = 1
for h in [1, 0.5, 0.25]:
    V = tredjegrad(x-h)
    M = tredjegrad(x)
    H = tredjegrad(x+h)
    forover = (H-M)/h
    sentral = (H-V)/(2*h)
    print("Avstand", h, "Feil forover", abs(forover-3), "Feil sentral", abs(sentral-3))
```

Feilen i foroverdifferansen går fra 4 til 1,75 og så til 0,8125. Den blir omtrent halvert når $h$ halveres. Feilen i den sentrale differansen deles på fire hver gang. Her er $u'''=6$ og alle høyere deriverte null, så denne feilen er nøyaktig $h^2$.
:::
