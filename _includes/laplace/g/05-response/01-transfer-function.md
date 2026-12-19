### Fra differensialligning til blokk

Vi bruker igjen $y''+3y'+2y=f$. Systemet er **lineært** fordi responser kan summeres og skaleres når startverdiene er null. Det er **tidsinvariant** fordi en forsinkelse av hele pådraget gir den samme forsinkelsen av responsen når systemet starter i ro.

Skriv $y''=f-3y'-2y$. Integrerer vi én gang, får vi $y'$, og integrerer vi én gang til, får vi $y$. Det er dette pilene viser. De to nederste pilene fører verdier tilbake til summen.

![](/_includes/laplace/g/05-response/feedback-loop.svg){fig-alt="Fra f trekkes 3 ganger y-derivert og 2 ganger y. Resultatet y-dobbeltderivert integreres to ganger til y." width=595}

I $s$-planet erstattes hver integrasjon fra null med en faktor $1/s$. Med **null startverdier** går vi fra $s^2Y$ via $sY$ til $Y$. Hele skjemaet kan erstattes med én blokk, **overføringsfunksjonen** $H$.

$$
\begin{aligned}
H(s)&=\frac{Y(s)}{F(s)}=\frac{1}{s^2+3s+2},\\
Y(s)&=H(s)F(s).
\end{aligned}
$$

For andre startverdier kommer det et ekstra bidrag til $Y$, slik vi så i [kapittel 3](laplace-03-inverse.qmd#poler). Det bidraget må regnes ut for seg.

### Hva betyr produktet i tid?

La $h=\mathcal L^{-1}\{H\}$. For vanlige signaler som er null før start, svarer produktet $HF$ til **konvolusjon** i tid,

$$
y(t)=(h*f)(t)=\int_0^t h(t-v)f(v)\,dv.
$$

Hvert tidligere pådrag ved tiden $v$ får vekten $h(t-v)$. Det er derfor en puls som er over, fremdeles kan påvirke svaret. For å se hvorfor transformen blir et produkt, sett $\tau=t-v$ etter å ha byttet integrasjonsrekkefølge. Området $0\le v\le t$ blir $v,\tau\ge0$, og $e^{-st}=e^{-sv}e^{-s\tau}$. De to integralene gir da $F(s)$ og $H(s)$.
