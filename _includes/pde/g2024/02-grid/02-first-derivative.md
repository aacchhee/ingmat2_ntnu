### Se til venstre og høyre

Vi holder tiden fast og måler tre temperaturer.

| Sted | 0 cm | 1 cm | 2 cm |
|:---|---:|---:|---:|
| Temperatur (°C) | 60 | 30 | 20 |

Mellom de to ytterste termometrene synker temperaturen 40 grader over 2 cm. Vi kan bruke stigningen på linjen mellom dem til å anslå $u_x$ i midten. Kall de tre verdiene $V$, $M$ og $H$ fra venstre mot høyre. Avstanden fra venstre til høyre er $2h$.

$$
u_x\approx\frac{H-V}{2h}.
$$

Dette kalles en **sentral differanse** fordi vi går like langt til begge sider av punktet. Vi beholder $V=60$, $M=30$ og $H=20$ på de samme stedene.

- Ved 0 cm har vi bare en nabo til høyre. En **foroverdifferanse** bruker $(M-V)/h$. Vi får $(30-60)/1=-30$ °C/cm.
- Ved 1 cm bruker vi $(H-M)/h$ for å se framover. Det gir $(20-30)/1=-10$ °C/cm. Ser vi i stedet mot venstre fra 1 cm, får vi **bakoverdifferansen** $(M-V)/h=-30$ °C/cm.

### Sammenlign tre stigningstall

```{pyodide-python}
#| label: rod-g-stigning
V, M, H = 60, 30, 20
h = 1
print("Til venstre:", (M-V)/h)
print("Til høyre:", (H-M)/h)
print("Over begge intervallene:", (H-V)/(2*h))
```

De to korte linjene har stigning $-30$ og $-10$ °C/cm. Den lange har stigning $-20$ °C/cm. Prøv å endre `M` til 40. Hvorfor endres bare de to første svarene?
