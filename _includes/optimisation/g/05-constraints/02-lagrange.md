### To gradienter som peker langs samme linje

Skriv kravet som $g(x,y)=x+y-2=0$. Øker vi $x$ med 1 km, må vi redusere $y$ med 1 km for å holde oss på veien. En tangentvektor er derfor $\vec v=(1,-1)^T$. Gradienten $\nabla g=(1,1)^T$ står vinkelrett på veien fordi $\nabla g\cdot\vec v=1-1=0$.

I punktet $(1,1)$ er $\nabla f=(2,2)^T$. Også her får vi $\nabla f\cdot\vec v=2-2=0$. Veien og sirkelen har felles tangent, og begge gradientene står vinkelrett på denne tangenten.

Hvorfor gjelder dette mer generelt? Langs en glatt nivåkurve er funksjonsverdien konstant. Endringsraten langs kurven er derfor null. I et punkt med tangentvektor $\vec v$ er denne raten [skalarproduktet](felles-02-partials.qmd#gradient-at-point) av gradienten og $\vec v$. Dermed står en gradient som er ulik null, vinkelrett på nivåkurven.

I et ekstremalpunkt som ikke er et endepunkt på kurven, må også endringsraten til $f$ langs kurven være null. Når $\nabla g\ne 0$, må derfor $\nabla f$ være et multiplum av $\nabla g$, også når $\nabla f$ selv er null.

**Lagranges metode** går ut på å finne et tall $\lambda$, kalt en **Lagrange-multiplikator**, slik at

$$
\nabla f=\lambda\nabla g,\qquad g=0.
$$

Dette er et nødvendig krav ved et lokalt ekstremalpunkt på en glatt kurve når funksjonene er kontinuerlig deriverbare og $\nabla g\ne 0$ der. Punkter med $\nabla g=0$ og eventuelle endepunkter må undersøkes for seg. Vi må også avgjøre hva slags punkt vi har funnet.

Vi kan samle ligningene ved å lage **Lagrange-funksjonen** $\mathcal L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$ og sette de tre partiellderiverte lik null.

### Bruk veien som kontroll

For veien er $\nabla f=(2x,2y)^T$ og $\nabla g=(1,1)^T$. Vi får

$$
\begin{gathered}
2x=\lambda,\quad 2y=\lambda,\\
x+y=2.
\end{gathered}
$$

De to første ligningene gir $x=y$. Den siste gir da $x=y=1$ og $\lambda=2$. Vi kjenner igjen punktet fra forrige fane. Der viste vi også at det faktisk gir den minste avstanden.

Tallet $\lambda$ forteller i tillegg hvor raskt den minste verdien av $f$ endrer seg når vi endrer høyre side av kravet $x+y=2$. Flytter vi veien til $x+y=2{,}1$, blir det nærmeste punktet $x=y=1{,}05$. Den minste kvadrerte avstanden blir $2\cdot1{,}05^2=2{,}205$ km², omtrent $\lambda\cdot0{,}1=0{,}2$ km² mer enn før.

Husk at $\lambda$ er ukjent, akkurat som $x$ og $y$. Endre `x` og `y` til et annet punkt på veien, for eksempel $(0,2)$. Prøv så flere verdier av `lam`. Finnes det en verdi som gir avvik null i begge gradientligningene?

```{.pyodide-python}
#| label: optimisation-constraints-lagrange-check
x, y = 1, 1
lam = 2
print("Avvik fra veikravet:", x+y-2)
print("Avvik i x-ligningen:", 2*x-lam)
print("Avvik i y-ligningen:", 2*y-lam)
```

Et null i første linje forteller bare at punktet er tillatt. I $(0,2)$ gir `lam = 0` avvik null i $x$-ligningen, og `lam = 4` gir avvik null i $y$-ligningen. Ingen verdi av $\lambda$ gir null i begge, så punktet er ingen kandidat. Fra $(0,2)$ kan vi fremdeles gå langs veien og komme nærmere hytta.
