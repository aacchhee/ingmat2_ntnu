### Når kravene ikke kan oppfylles samtidig

Vi tar et mindre eksempel for å se hvordan vi kan finne et best mulig svar med papir og blyant. Kan du finne $x$ og $y$ slik at alle tre ligningene stemmer?

$$
\begin{gathered}
x+y=1,\\
x+2y=2,\\
y=2.
\end{gathered}
$$

Trekk den første ligningen fra den andre. Da må $y=1$, mens den siste krever $y=2$. Vi lar hvert krav telle like mye og skriver ned summen av kvadrerte avvik,

$$
\begin{aligned}
S(x,y)={}&(x+y-1)^2\\
&+(x+2y-2)^2\\
&+(y-2)^2.
\end{aligned}
$$

I et bunnpunkt må begge de partiellderiverte være null. Deriver ett ledd om gangen. For eksempel gir $(x+2y-2)^2$ bidraget $4(x+2y-2)$ når vi deriverer med hensyn på $y$. Etter å ha delt begge ligningene på 2 og samlet ledd får vi

$$
\begin{gathered}
2x+3y=3,\\
3x+6y=7.
\end{gathered}
$$

Disse kalles **normalligningene**. Løs dem ved å trekke tre ganger den første fra to ganger den andre. Da får vi $3y=5$ og dermed $y=5/3$ og $x=-1$.

Er dette virkelig bunnen? Vi kontrollerer svaret på samme måte som etter [Newton-steget](optimisation-02-descent.qmd#opti-g-descent-newton). Sett $x=-1+s$ og $y=5/3+t$ inn i $S$ og gang ut. De lineære leddene faller bort, og økningen fra startpunktet blir

$$
\begin{gathered}
S(-1+s,5/3+t)-S(-1,5/3)\\
=(s+t)^2+(s+2t)^2+t^2.
\end{gathered}
$$

Hvis $t\ne 0$, er siste kvadrat positivt. Hvis $t=0$ og $s\ne0$, er de to første positive. Enhver flytting øker altså kvadratsummen, så vi har funnet bunnen.

### Les radene i Python

Vi skriver de tre opprinnelige ligningene som en tabell. Hver rad i `A` inneholder tallene foran $x$ og $y$. Den siste raden er `[0, 1]` fordi siste ligning bare inneholder $y$. Listen `b` inneholder høyresidene i samme rekkefølge. `lstsq` er en forkortelse for *least squares*. Det første resultatet, nummer 0 i Python, inneholder de to ukjente.

```{pyodide-python}
#| label: opti-g-fit-krav
import numpy as np

A = [[1, 1], [1, 2], [0, 1]]
b = [1, 2, 2]
x, y = np.linalg.lstsq(A, b, rcond=None)[0]
print("x og y:", x, y)
print("Avvik:", x+y-b[0], x+2*y-b[1], y-b[2])
```

### Hva forteller avvikene?

Avvikene er $-1/3$, $1/3$ og $-1/3$. Summen av kvadratene er $1/3$. Bytt siste tall i `b` til 1. Hvorfor blir nå alle tre avvikene null eller svært nær null?

En kort skrivemåte for ligningene er $A\mathbf z=\mathbf b$, der $\mathbf z$ er kolonnen med $x$ og $y$. Normalligningene skrives $A^\mathsf T A\mathbf z=A^\mathsf T\mathbf b$. Symbolet $\mathsf T$ betyr at rader og kolonner bytter plass. Du kan kjenne igjen den første normalligningen ved å gange hvert avvik med tallet foran $x$ i den aktuelle raden og summere til null. Den andre bruker tallene foran $y$.
