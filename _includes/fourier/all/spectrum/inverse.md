### Den inverse transformen

Nå holder vi $t$ fast og legger sammen bidragene fra alle frekvensene.
$$
f(t)=\frac1{2\pi}\int_{-\infty}^{\infty}
 F(\omega)e^{j\omega t}\,d\omega.
$$
Når både $f$ og $F$ er absolutt integrerbare, gjelder formelen i kontinuitetspunktene til $f$. For stykkevis glatte pulser kan vi ta grensen av integralet fra $-B$ til $B$ når $B$ vokser. Ved sprang får vi middelverdien. Dermed gir inversen av $2\sin(\omega)/\omega$ den opprinnelige pulsen med verdi $1/2$ i begge ender.

For et reelt signal kan vi også legge sammen to integraler over positive frekvenser,
$$
\begin{aligned}
f(t)&=\int_0^\infty A(\omega)\cos(\omega t)\,d\omega\\
&\quad+\int_0^\infty B(\omega)\sin(\omega t)\,d\omega,
\end{aligned}
$$
der $A=\operatorname{Re} F/\pi$ og $B=-\operatorname{Im} F/\pi$. Det er de samme cosinus- og sinusintegralene som før, nå over hele tidsaksen.

### Et skjevt frekvensbånd

Sett $F(\omega)=1$ på $[0,1]$ og null ellers. Integrasjon gir for $t\ne0$
$$
f(t)=\frac{e^{jt}-1}{2\pi jt}.
$$
Ved $t=0$ får vi $1/(2\pi)$. Signalet er komplekst fordi vi bare tok med positive frekvenser og mangler speilbildet.

### Bytt om på tid og frekvens

Hvis $f(t)\longleftrightarrow F(\omega)$, gir inversformelen også **dualitet**
$$
F(t)\longleftrightarrow 2\pi f(-\omega).
$$
Bruk dette på pulsen. Transformen av $2\sin(t)/t$ er $2\pi$ for $|\omega|<1$, null for $|\omega|>1$ og $\pi$ ved kantene med symmetrisk grense.

### Valgfritt om laplacetransformen

Den ensidige laplacetransformen er $\int_0^\infty f(t)e^{-st}\,dt$, der $s$ kan være kompleks. Når signalet er null før start og $\int_0^\infty |f(t)|\,dt<\infty$, kan vi sette $s=j\omega$ og få fouriertransformen. For et signal som også finnes før start, må vi ta med den negative delen av tidsaksen i fouriertransformen.

For et signal som er 1 fra tid null og 0 før det, er laplacetransformen $1/s$ for $\operatorname{Re}(s)>0$. Setter vi $s=j\omega$, forsvinner dempingen og det vanlige integralet konvergerer ikke. I fane 3.6 ser vi hvordan vi likevel kan beskrive frekvensene i dette signalet.
