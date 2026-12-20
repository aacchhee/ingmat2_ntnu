### Et tilbud til glassfabrikken

En annen bedrift vil leie alle de 120 plassene og kjøpe hele plastlageret på 1800 kg. Den tilbyr $u$ kroner per kasseplass og $v$ kroner per kg plast. Hva må den tilby for at ressursene til hver kasse skal være verdt minst like mye som inntekten fra glassene?

| Én kasse | Verdi av ressursene i kr | Inntekt i kr |
|:---|---:|---:|
| Ølglass | $u+20v$ | 25 |
| Champagneglass | $u+12v$ | 20 |

Vi vil ha $u+20v\ge 25$ og $u+12v\ge 20$. Begge prisene skal være minst null. Prøv først tilbudet $u=15$ og $v=0{,}50$. Er det godt nok for begge kassetypene?

```{.pyodide-python}
#| label: optimisation-dual-price-offer
u = 15
v = 0.50
print("Ressurser til én kasse ølglass i kr", u + 20*v)
print("Ressurser til én kasse champagneglass i kr", u + 12*v)
print("Samlet tilbud i kr", 120*u + 1800*v)
```

Tilbudet dekker begge typene. Ressursene til én kasse ølglass er verdt 25 kr og ressursene til én kasse champagneglass 21 kr. For alle ressursene får vi 2700 kr.

### Hvorfor gir tilbudet en øvre grense?

For hver kasse kan vi erstatte inntekten med ressursverdien uten å få et lavere tall. Siden fabrikken bare kan bruke ressursene den har, får vi

$$
\begin{aligned}
25x+20y
&\le (u+20v)x+(u+12v)y\\
&=u(x+y)+v(20x+12y)\\
&\le 120u+1800v.
\end{aligned}
$$

Den siste ulikheten bruker at $u$ og $v$ er ikke-negative. Med prisene vi prøvde, kan ingen tillatt plan gi mer enn 2700 kr. Planen $(45,75)$ gir 2625 kr. Vi mangler fortsatt en forklaring på om det går an å tjene de siste 75 kronene.
