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

For andre startverdier kommer det et ekstra bidrag til $Y$, slik vi så i [kapittel 3](laplace-03-inverse.qmd#distinct-poles). Det bidraget må regnes ut for seg.

### Hva betyr produktet i tid?

La $h=\mathcal L^{-1}\{H\}$. For vanlige signaler som er null før start, svarer produktet $HF$ til **konvolusjon** i tid,

$$
y(t)=(h*f)(t)=\int_{0^-}^t h(t-v)f(v)\,dv.
$$

Hvert tidligere pådrag ved tiden $v$ får vekten $h(t-v)$. Det er derfor en puls som er over, fremdeles kan påvirke svaret.

I [kretsen fra fane 4.1](laplace-04-impulse.qmd#pulse-response) er det fortsatt energi i kondensatoren og spolen når pulsen er over ved $t=4$ s. Kondensatoren har ladningen $y(4)\approx0{,}61$ C og lades ut med strømmen $y'(4)\approx-0{,}36$ A gjennom spolen og motstanden. Etter $t=4$ er $f=0$, og disse verdiene blir nye startverdier for $y''+3y'+2y=0$. Responsen blir en sum av ledd med $e^{-t}$ og $e^{-2t}$ og går mot null.

Som i [fane 4.2](laplace-04-impulse.qmd#dirac) starter integralet ved $0^-$, slik at en impuls i $f$ ved null teller fullt ut. For å se hvorfor transformen blir et produkt, sett $\tau=t-v$ etter å ha byttet integrasjonsrekkefølge. Området $0^-\le v\le t$ blir $v\ge0^-$ og $\tau\ge0$, og $e^{-st}=e^{-sv}e^{-s\tau}$. De to integralene gir da $F(s)$ og $H(s)$.
