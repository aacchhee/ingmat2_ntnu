### Hva er den inverse transformen av 1?

Del polynomene i $F(s)=(s+3)/(s+1)$. Vi får $1+2/(s+1)$. Vi kjenner igjen det siste leddet. Men en konstant i **tid** har transform $1/s$ når konstanten er 1. Hva gir da tallet 1 i **transformen**?

Tenk deg en rektangulær puls som starter ved null og har bredde $a>0$ og høyde $1/a$. Arealet er 1 uansett hvor liten $a$ blir. Når $a$ går mot null, får vi **Diracs delta**, $\delta(t)$, i den forstand at integraler mot glatte funksjoner nærmer seg verdien av funksjonen i null. Delta er en generalisert funksjon. En pil i en tegning markerer pulsens areal.

For en puls ved tiden $d$ gjelder

$$
\begin{aligned}
\int_{-\infty}^{\infty}\delta(t-d)\,dt&=1,\\
\int_{-\infty}^{\infty}f(t)\delta(t-d)\,dt&=f(d).
\end{aligned}
$$

Den siste regelen gjelder når $f$ er glatt rundt $d$. Utenfor $d$ er impulsen null. Dermed kan vi skrive $f(t)\delta(t-d)=f(d)\delta(t-d)$, også når $d=0$.

### Ta med hele impulsen ved start

Vi lar den ensidige transformen starte ved $0^-$, rett før null, slik at en eventuell impuls ved null teller fullt ut. For $d\geq 0$ gir utplukkingsregelen

$$
\int_{0^-}^\infty e^{-st}\delta(t-d)\,dt=e^{-sd}.
$$

Spesielt er $\mathcal L\{\delta(t)\}=1$. Den rektangulære pulsen ovenfor har transform $(1-e^{-sa})/(sa)$, og den går også mot 1 når $a$ går mot null. Dermed er svaret på åpningsspørsmålet om brøken $f(t)=\delta(t)+2e^{-t}u(t)$.

Det er en nær sammenheng mellom sprang og impulser. Integral av en enhetsimpuls fra før pulsen til tiden $t$ gir et enhetssprang. I denne generaliserte betydningen er $u'(t-d)=\delta(t-d)$. Regelen for derivasjon gir da $s(1/s)-u(0^-)=1$. Bruker du $u(0^+)=1$ her, har du hoppet over impulsen ved start.
