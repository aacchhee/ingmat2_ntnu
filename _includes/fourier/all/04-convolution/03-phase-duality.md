### Fra fasevinkel til forsinkelse

I $4\cos(3t-6)=4\cos(3(t-2))$ er forsinkelsen 2. Start med transformen til $\cos(3t)$, gang med 4 og bruk tidsforskyvningen. En faktor foran $\delta(\omega-a)$ kan erstattes med verdien sin ved $a$. Dermed blir svaret

$$
\begin{aligned}
F(\omega)&=4\pi e^{-6j}\delta(\omega-3)\\
&\quad+4\pi e^{6j}\delta(\omega+3).
\end{aligned}
$$

Pilene beholder plasseringen. På de to sidene av null endres fasen med motsatt fortegn.

### Når tabellen må leses baklengs

For $2u(t)$ gir tabellen $2\pi\delta(\omega)+2/(j\omega)$. Transformer dette uttrykket én gang til, nå som funksjon av $t$. Første ledd gir $2\pi$. Det andre gir $-2\pi\operatorname{sgn}(\omega)$ ved dualitet med fortegnsfunksjonen. Summen er $4\pi u(-\omega)$ i betydningen distribusjoner. Det passer med at to transformasjoner speiler signalet og ganger det med $2\pi$.

Prøv til slutt å dele opp
$$
\begin{aligned}
f(t)&=\frac{2}{j(t-1)}\\
&\quad+4\pi[\delta(t+1)+\delta(t-1)].
\end{aligned}
$$
Den første brøken er en forskjøvet hovedverdi. Vi bruker resultatet over med forsinkelse 1. De to impulsene gir $4\pi(e^{j\omega}+e^{-j\omega})$. Dermed er
$$
\begin{aligned}
F(\omega)&=-2\pi e^{-j\omega}\operatorname{sgn}(\omega)\\
&\quad+8\pi\cos\omega.
\end{aligned}
$$
