### Hvor var punktet sist?

Vi har brukt nabopunkter til å beregne $u_{xx}$. Vi kan gjøre akkurat det samme i tid. La $M$ være utslaget nå, $F$ utslaget ved forrige tidspunkt og $N$ utslaget ved neste. $V$ og $H$ er naboene nå.

$$
\begin{aligned}
u_{tt}&\approx \frac{N-2M+F}{(\Delta t)^2},\\
u_{xx}&\approx \frac{V-2M+H}{h^2}.
\end{aligned}
$$

Kall differansen i rom $D=V-2M+H$ og sett $\nu=c\Delta t/h$. Vi setter anslagene inn i bølgeligningen, ganger med $(\Delta t)^2$ og løser for det nye utslaget.

$$
N=2M-F+\nu^2D.
$$

Stabilitetskravet for denne eksplisitte metoden i én romretning er $\nu\leq1$. Bølgen kan altså gå høyst én gitteravstand per steg. En måte å forstå begrensningen på er å følge et utslag som begynner i ett punkt. Metoden kan bare gi det videre til de nærmeste naboene i første steg. Hvis den fysiske bølgen går raskere, klarer ikke beregningen å følge den.

I eksempelet fra første fane er $\nu=1$. Leddet $2M$ faller da bort mot $-2M$, og vi får

$$
N=V+H-F.
$$

### Det første steget er annerledes

Ved start mangler vi $F$. I stedet kjenner vi starthastigheten $w=u_t(x,0)$ i punktet. Bruk en sentral differanse i tid, $(N-F)/(2\Delta t)=w$. Da er $F=N-2\Delta t\,w$. Sett dette inn i den generelle formelen over og samle de to leddene med $N$. Første steg blir

$$
N=M+\Delta t\,w+\frac{\nu^2}{2}D.
$$

Med null starthastighet og $\nu=1$ står vi igjen med $N=(V+H)/2$. Prøv nå et punkt med $V=H=0$, $M=2$ cm og starthastighet 1 cm/s. Sett $h=1$ m, $c=1$ m/s og $\Delta t=0{,}5$ s. Regn ut de tre bidragene før du kjører.

```{.pyodide-python}
#| label: pde-string-initial-velocity
V, M, H = 0, 2, 0
w = 1
dt = 0.5
c = 1
h = 1
nu = c*dt/h
N = M + dt*w + nu**2/2*(V-2*M+H)
print("Første utslag i cm:", N)
```

Leddet med starthastigheten gir $+0{,}5$ cm og krumningen gir $-0{,}5$ cm. Punktet har samme utslag ved de to tidene. Betyr det at det har stått stille?

### Samme utslag, ulik bevegelse

Vi går tilbake til $\nu=1$. Tenk deg at begge naboene og midten har utslag null nå. Prøv `forrige` lik 2 og deretter $-2$.

```{.pyodide-python}
#| label: pde-string-previous-value
venstre = 0
hoyre = 0
forrige = 2
ny_hoyde = venstre + hoyre - forrige
print("Neste utslag i cm:", ny_hoyde)
```

Med forrige utslag 2 blir neste utslag $-2$. Når vi endrer fortegnet til forrige utslag, skifter også neste utslag fortegn. Et enkelt bilde av strengen kan ikke fortelle oss hvilken vei den beveger seg.

::: {.reading-step title="Gå i dybden · Samme form, ulik start"}
Vi har $V=H=1$ cm, $M=3$ cm, $\nu=0{,}5$ og $\Delta t=0{,}1$ s. Da er $D=1-6+1=-4$ cm. Bidraget fra krumningen er $0{,}5^2\cdot(-4)/2=-0{,}5$ cm.

Fra ro blir neste utslag $3-0{,}5=2{,}5$ cm. Gi så midtpunktet en fart på 6 cm/s oppover. Vi må legge til $0{,}1\cdot6=0{,}6$ cm og får 3,1 cm. Nå stiger punktet det første steget selv om akselerasjonen ved start peker ned.
:::
