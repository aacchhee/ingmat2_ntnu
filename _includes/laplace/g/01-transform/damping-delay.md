### Første skiftteorem

Ganger vi signalet med $e^{-at}$, blir vekten i integralet $e^{-(s+a)t}$. Dermed har vi

$$
e^{-at}f(t)\longleftrightarrow F(s+a).
$$

For $a>0$ dempes signalet. På den reelle $s$-aksen flyttes grafen til $F$ mot venstre. For eksempel blir $1/s$ til $1/(s+1)$ når vi demper et konstant enhetssignal med $e^{-t}$.

For $g(t)=t\sin(3t)$ gir tabellen $G(s)=6s/(s^2+9)^2$. Bytt ut **alle** forekomster av $s$ når du demper signalet.

$$
\mathcal L\{e^{-2t}g(t)\}
=\frac{6(s+2)}{((s+2)^2+9)^2}.
$$

### Andre skiftteorem

For å slå på et signal ved tiden $d\geq 0$ bruker vi **enhetsspranget**, også kalt Heaviside-funksjonen. Vi skriver

$$
u_d(t)=u(t-d)=
\begin{cases}0,&t<d,\\1,&t\geq d.\end{cases}
$$

Da er $u(t)=u_0(t)$ og $\mathcal L\{u(t)\}=1/s$. Noen velger verdien $1/2$ akkurat i spranget. I NumPy angir andre argument i `np.heaviside(t-d, 1.0)` hvilken verdi vi vil ha der.

Et forsinket signal er null før $d$ og følger deretter den opprinnelige kurven fra starten. Vi skriver dette som $u(t-d)f(t-d)$. Sett $\tau=t-d$ i integralet.

$$
\begin{aligned}
&\int_d^\infty e^{-st}f(t-d)\,dt\\
&\quad=e^{-sd}\int_0^\infty e^{-s\tau}f(\tau)\,d\tau\\
&\quad=e^{-sd}F(s).
\end{aligned}
$$

Det andre skiftteoremet kan altså skrives

$$
u(t-d)f(t-d)\longleftrightarrow e^{-sd}F(s).
$$

Dermed er $u(t-d)\longleftrightarrow e^{-sd}/s$. Legg merke til forskjellen mellom å dempe og å vente. Demping endrer argumentet i $F$. Forsinkelse gir en faktor utenfor $F$.
