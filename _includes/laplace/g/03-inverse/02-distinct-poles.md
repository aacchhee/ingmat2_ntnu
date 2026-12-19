### To startverdier

La $y''+4y'+3y=9$ med $y(0)=2$ og $y'(0)=-1$. Husk begge startverdiene når du transformerer $y''$.

$$
\begin{aligned}
9/s={}&(s^2Y-2s+1)\\
&+4(sY-2)+3Y.
\end{aligned}
$$

Samle leddene med $Y$.

$$
\begin{aligned}
(s^2+4s+3)Y&=9/s+2s+7.
\end{aligned}
$$

Leddet $9/s$ kommer fra påvirkningen. Resten av høyre side kommer fra startverdiene. Deler vi på $s^2+4s+3=(s+1)(s+3)$ og samler til én brøk, får vi

$$
Y(s)=\frac{2s^2+7s+9}{s(s+1)(s+3)}.
$$

### Delbrøkoppspalting

Etter at felles faktorer er forkortet, kaller vi røttene i nevneren **poler** og røttene i telleren **nullpunkter**. Her er polene $0,-1,-3$. Vi prøver ett ledd for hver pol.

$$
Y(s)=\frac As+\frac B{s+1}+\frac C{s+3}.
$$

Gang med fellesnevneren. Nå har vi en likhet mellom polynomer som gjelder for alle $s$, også der den opprinnelige brøken ikke var definert.

$$
\begin{aligned}
2s^2+7s+9={}&A(s+1)(s+3)\\
&+Bs(s+3)+Cs(s+1).
\end{aligned}
$$

| Velg | Ligningen som står igjen | Koeffisient |
|:---|:---|:---|
| $s=0$ | $3A=9$ | $A=3$ |
| $s=-1$ | $-2B=4$ | $B=-2$ |
| $s=-3$ | $6C=6$ | $C=1$ |

Dermed blir $y(t)=3-2e^{-t}+e^{-3t}$. Kontroller $3-2+1=2$ og $2-3=-1$. Etter lang tid er begge eksponentialleddene små, og løsningen nærmer seg 3.

### Mønsteret

En brøk med tellergrad $m$ lavere enn nevnergrad $n$ kan skrives på formen

$$
F(s)=K\frac{\prod_{i=1}^m(s+r_i)}{\prod_{i=1}^n(s+p_i)}.
$$

Etter forkorting er $K$ forholdet mellom koeffisientene foran de høyeste potensene i telleren og nevneren. Tallene $r_i$ og $p_i$ kan være komplekse. Her betyr $\prod$ at vi ganger sammen faktorene. Nullpunktene er $-r_i$ og polene $-p_i$. Når polene er ulike, blir

$$
\begin{aligned}
F(s)&=\sum_{i=1}^n\frac{A_i}{s+p_i},\\
f(t)&=\sum_{i=1}^n A_i e^{-p_i t}.
\end{aligned}
$$

Hvis tellergraden er minst like stor som nevnergraden, starter vi med polynomdivisjon. I [kapittel 4](laplace-04-impulse.qmd#dirac) ser vi hva et konstant ledd da betyr.
