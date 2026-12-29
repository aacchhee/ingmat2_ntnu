### Hvor raskt beveger en slede seg?

En slede glir langs en skinne. Under en prøvekjøring kjenner vi bevegelsen. Med tid $t$ i sekunder er posisjonen $s(t)=t^3$ i meter. Ved $t=1$ s er derfor referansehastigheten $s'(1)=3$ m/s. Hvor ofte bør vi lese av posisjonen for å anslå denne hastigheten?

Her har vi lagt inn to små målefeil. Bruk først alle målingene. Bruk deretter bare annenhver rad, slik at tidssteget øker fra 0,1 til 0,2 s.

| Tid (s) | Referanse (m) | Målt (m) |
|---:|---:|---:|
| 0,8 | 0,512 | 0,512 |
| 0,9 | 0,729 | 0,723 |
| 1,0 | 1,000 | 1,000 |
| 1,1 | 1,331 | 1,337 |
| 1,2 | 1,728 | 1,728 |

### Hva skjer med seks millimeter?

Kall de tre posisjonene ved $1-h$, $1$ og $1+h$ for $V$, $M$ og $H$. Med [sentral differanse](#first-derivative) får vi $(H-V)/(2h)$. Er målefeilene i de to ytterpunktene $e_V$ og $e_H$, blir bidraget til hastighetsfeilen

$$
\frac{e_H-e_V}{2h}.
$$

Ved $h=0{,}1$ s ligger venstre måling 6 mm for lavt og høyre 6 mm for høyt. Det gir $0{,}012$ m delt på $0{,}2$ s, altså **0,06 m/s for mye**. Hva ville skjedd om begge lå 6 mm for høyt?

For $s(t)=t^3$ gir den sentrale differansen uten støy $3+h^2$ ved $t=1$. Halverer vi $h$, blir denne **diskretiseringsfeilen** en firedel så stor. Samtidig dobles bidraget fra en gitt forskjell i målefeil. Hvilket tidssteg tror du gir best sentralt anslag i hver kolonne?

```{.pyodide-python}
#| label: pde-grid-noisy-velocity
#| task: "Anslå hastigheten ved 1 s fra s=t³ og fra målingene. Sammenlign tre differanser ved to tidssteg med 3 m/s. Undersøk hvordan fortegnet på én målefeil påvirker resultatet."
#| feedback-policy: measurement-study
import numpy as np

t = np.array([0.8, 0.9, 1, 1.1, 1.2])
maalt = np.array([0.512, 0.723, 1, 1.337, 1.728])
print("Referanse ved 1 s: 3 m/s")
print("             Fram   Bak   Sentral (m/s)")
for k in [1, 2]:
    h = k*0.1
    print("Tidssteg", h, "s")
    for navn, s in [("Uten støy", t**3), ("Målt     ", maalt)]:
        V, M, H = s[2-k], s[2], s[2+k]
        fram = (H-M)/h
        bak = (M-V)/h
        sentral = (H-V)/(2*h)
        print(navn, f"{fram:7.2f} {bak:6.2f} {sentral:7.2f}")
```

Kontroller én rad for hånd. Endre så `1.337` til `1.325`. Hvilket anslag ved 0,1 s står stille? Forklar hvorfor det er vanskelig å anbefale et tidssteg ut fra bare én prøvekjøring.

I [kapittel 4](pde-04-rod.qmd#signal-filter) skal vi beholde alle målepunktene og prøve å dempe støyen før vi deriverer.
