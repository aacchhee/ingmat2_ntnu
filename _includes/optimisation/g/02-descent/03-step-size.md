### En smalere dal

Vi beholder bunnen i $(2,-1)$ og gjør dalen brattere i $y$-retningen. Den nye målfunksjonen er

$$
f(x,y)=(x-2)^2+4(y+1)^2+5.
$$

Nå er gradienten $(2x-4,8(y+1))^T$. I $(3,2)$ er den $(2,24)^T$. Med $\alpha=1/2$ kommer vi til $(2,-10)$. Vi treffer riktig $x$ med én gang, men drar altfor langt i $y$-retningen. Høyden stiger fra 42 til 329.

### Prøv fra samme start

Vi **halverer** $\alpha$ til vi finner en lavere verdi. Hvert forsøk starter fra det samme punktet. Hva blir den første verdien av $\alpha$ som virker?

```{.pyodide-python}
#| label: optimisation-descent-step-halving
def f(x, y):
    return (x-2)**2 + 4*(y+1)**2 + 5

x, y = 3, 2
gx, gy = 2*x - 4, 8*(y+1)
alfa = 0.5
for forsok in range(8):
    ny_x = x - alfa*gx
    ny_y = y - alfa*gy
    print("Skrittfaktor", alfa, "  Høyde", f(ny_x, ny_y))
    if f(ny_x, ny_y) < f(x, y):
        print("Godtar punktet", ny_x, ny_y)
        break
    alfa = alfa / 2
```

Med $\alpha=1/4$ får vi $x=2{,}5$, $y=-4$ og høyden $41{,}25$. Det er lavere enn 42, så vi godtar steget. Prøv å starte med `alfa = 0.125`. Da blir høyden bare $5{,}5625$. Testen finner et steg som gir nedgang. Den kan godta et steg selv om et kortere steg hadde gitt større nedgang.

I en hel iterasjon sjekker vi først om gradienten er liten. Hvis ingen forsøk gir nedgang, bør vi stoppe og melde fra. Vi har da ingen grunn til å flytte til det siste prøvepunktet.
