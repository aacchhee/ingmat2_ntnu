### Hvor kommer sinus og cosinus fra?

Eulers formel gir $e^{jbt}=\cos(bt)+j\sin(bt)$ for reelt $b$. Setter vi $a=-jb$ i integralet fra forrige fane, er $\operatorname{Re}(a)=0$. For $\operatorname{Re}(s)>0$ får vi da

$$
\frac{1}{s-jb}=\frac{s+jb}{s^2+b^2}.
$$

For reell $s>0$ kan vi lese av cosinus fra realdelen og sinus fra imaginærdelen. For kompleks $s$ får vi de samme formlene ved å legge sammen og trekke fra transformene av $e^{jbt}$ og $e^{-jbt}$.

### En liten tabell

Her er $a,b,k$ reelle konstanter og $n=0,1,2,\ldots$. Fakultetet $n!$ er produktet av heltallene fra 1 til $n$, med $0!=1$. For udempede signaler i tabellen er $\operatorname{Re}(s)>0$ tilstrekkelig. For ledd med $e^{-at}$ bruker vi $\operatorname{Re}(s)>-a$.

::: {.table-responsive}
| $f(t)$ | $F(s)$ |
|:---|:---|
| $k$ | $k/s$ |
| $t$ | $1/s^2$ |
| $t^n$ | $n!/s^{n+1}$ |
| $e^{-at}$ | $1/(s+a)$ |
| $t^n e^{-at}$ | $n!/(s+a)^{n+1}$ |
| $\cos(bt)$ | $s/(s^2+b^2)$ |
| $\sin(bt)$ | $b/(s^2+b^2)$ |
| $e^{-at}\cos(bt)$ | $(s+a)/((s+a)^2+b^2)$ |
| $e^{-at}\sin(bt)$ | $b/((s+a)^2+b^2)$ |
| $t\cos(bt)$ | $(s^2-b^2)/(s^2+b^2)^2$ |
| $t\sin(bt)$ | $2bs/(s^2+b^2)^2$ |
| $1-e^{-at}$ | $a/(s(s+a))$ |
:::

I siste rad må begge leddene konvergere, altså $\operatorname{Re}(s)>0$ og $\operatorname{Re}(s)>-a$. Raden med $t^ne^{-at}$ gir for eksempel $t^2e^{-3t}\longleftrightarrow 2/(s+3)^3$ når $n=2$ og $a=3$. Vi utleder radene med en faktor $t$ i [kapittel 2](laplace-02-rules.qmd#scaling). For å ta med demping erstatter vi deretter $s$ med $s+a$, slik vi gjør i neste fane.

### Når kan vi regne ledd for ledd?

Integralet er lineært. Hvis $f\leftrightarrow F$ og $g\leftrightarrow G$, får vi for konstanter $c_1,c_2$

$$
\mathcal L\{c_1f+c_2g\}=c_1F+c_2G.
$$

Dette er samme regel som for en lineær avbildning $T$ av vektorer. Hvis $T(\mathbf u_i)=\mathbf v_i$ for $i=1,2$, er bildet av $c_1\mathbf u_1+c_2\mathbf u_2$ lik $c_1\mathbf v_1+c_2\mathbf v_2$, altså matrisen med kolonner $\mathbf v_1,\mathbf v_2$ ganget med kolonnen $(c_1,c_2)^\mathsf T$.

Prøv signalet

$$
\begin{aligned}
f(t)&=1-e^{-t}\cos(2t)\\
&\quad+3e^{-t}\sin(2t).
\end{aligned}
$$

Med $D=(s+1)^2+4$ blir

$$
\begin{aligned}
F(s)&=\frac1s-\frac{s+1}{D}+\frac6D\\
&=\frac{7s+5}{s(s^2+2s+5)}.
\end{aligned}
$$

**Hva med produkter?** Slå sammen eksponentene først i $e^t e^{-4t}=e^{-3t}$. Transformen blir $1/(s+3)$. Ganger du derimot $1/(s-1)$ med $1/(s+4)$, får du en annen brøk. I [kapittel 5](laplace-05-response.qmd#transfer-function) ser vi hvilken regneoperasjon i tid som gir et produkt i $s$.
