### Hva om signalet går dobbelt så fort?

La $f(t)\leftrightarrow F(s)$. For $a>0$ kan vi bytte variabel til $\tau=at$ i integralet. Siden $dt=d\tau/a$, blir

$$
\mathcal L\{f(at)\}=\frac1a F\left(\frac{s}{a}\right).
$$

Fra $\sin t\longleftrightarrow 1/(s^2+1)$ får vi dermed

$$
\mathcal L\{\sin(2t)\}
=\frac{1}{2}\frac{1}{(s/2)^2+1}=\frac{2}{s^2+4}.
$$

### Hvordan får vi en faktor $t$ inn i integralet?

Deriver vekten med hensyn på $s$. Da får vi $\partial_s e^{-st}=-te^{-st}$. Inne i området der integralet konvergerer absolutt, kan vi derivere under integraltegnet.

$$
F'(s)=-\int_0^\infty e^{-st}t f(t)\,dt.
$$

Altså er $\mathcal L\{tf(t)\}=-F'(s)$. Gjentar vi dette $n$ ganger, får vi

$$
\mathcal L\{t^n f(t)\}=(-1)^n F^{(n)}(s).
$$

Med $F(s)=1/s$ gir dette $n!/s^{n+1}$. For cosinus bruker vi regelen for den deriverte av en brøk.

$$
\begin{aligned}
\mathcal L\{t\cos(bt)\}
&=-\frac{(s^2+b^2)-2s^2}{(s^2+b^2)^2}\\
&=\frac{s^2-b^2}{(s^2+b^2)^2}.
\end{aligned}
$$

Prøv det samme med $b/(s^2+b^2)$. Da får du $2bs/(s^2+b^2)^2$, akkurat det vi brukte for $t\sin(bt)$ i kapittel 1.
