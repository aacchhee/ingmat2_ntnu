### Én liste over alle frekvensene

Sett $\omega_1=2\pi/L$. Bytter vi ut sinus og cosinus i [fourierrekken](fourier-01-series.qmd#koeffisienter) med uttrykkene over, får vi en sum over både positive og negative heltall.

$$
\begin{aligned}
f(t)&\sim\sum_{n=-\infty}^{\infty} c_n e^{jn\omega_1t},\\
c_n&=\frac1L\int_{-L/2}^{L/2}
 f(t)e^{-jn\omega_1t}\,dt.
\end{aligned}
$$

Fortegnene er motsatte. Ved beregning av $c_n$ får en bølge med akkurat samme frekvens faktoren $e^{jn\omega_1t}e^{-jn\omega_1t}=1$. De andre bølgene har gjennomsnitt null. Hvis vi kjenner $\omega_1$, er faktoren foran integralet $\omega_1/(2\pi)$.

For $n>0$ blir sammenhengen
$$
\begin{aligned}
c_0&=\frac{a_0}2,\\
c_n&=\frac{a_n-jb_n}2,\\
c_{-n}&=\frac{a_n+jb_n}2.
\end{aligned}
$$
For reelle signaler er $c_{-n}$ og $c_n$ komplekskonjugerte. Eksempelvis har $\cos(3t)$ med $L=2\pi$ to bidrag på $1/2$, ved $n=3$ og $n=-3$.

Vi summerer symmetrisk, fra $-N$ til $N$, og lar $N$ vokse. Da er delsummene de samme som i rekken med sinus og cosinus, og ved et sprang går de mot [middelverdien](fourier-01-series.qmd#grense).

### Hvor mye av perioden kjenner vi?

Hvis vi bare kjenner $f(t)=t$ på $(-1/2,1/2)$, har vi én hel periode ved $L=1$. Den odde symmetrien gir $c_0=0$. For $n\ne0$ forsvinner cosinusdelen i integralet. Delvis integrasjon av sinusdelen gir

$$
c_n=\frac{j(-1)^n}{2\pi n}.
$$

Krever vi i stedet periode 2, mangler vi halve perioden. Gjentar vi det kjente stykket to ganger, er bare de partallsnummererte frekvensene med i rekken for $L=2$. Fortsetter vi linjen helt fra $-1$ til 1, får vi en annen sagtann og $c_n=j(-1)^n/(\pi n)$ for $n\ne0$. Vi må altså oppgi hvordan vi fyller ut perioden.
