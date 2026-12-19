Nå deriverer vi signalet med hensyn på **tiden**. For en glatt funksjon gir delvis integrasjon

$$
\begin{aligned}
\mathcal L\{f'(t)\}
&=[e^{-st}f(t)]_0^\infty+sF(s)\\
&=sF(s)-f(0).
\end{aligned}
$$

Vi har valgt realdelen av $s$ stor nok til at leddet ved øvre grense forsvinner. Hver gang vi deriverer én gang til, kommer det en ny startverdi.

$$
\begin{aligned}
\mathcal L\{f''\}&=s^2 F-s f(0)-f'(0),\\
\mathcal L\{f'''\}&=s^3 F-s^2 f(0)\\
&\quad-s f'(0)-f''(0).
\end{aligned}
$$

Mer generelt, med $f^{(0)}=f$ og $n\ge 1$,

$$
\mathcal L\{f^{(n)}\}
=s^n F-\sum_{k=0}^{n-1}s^{n-1-k}f^{(k)}(0).
$$

For vanlige startverdiproblemer bruker vi verdiene ved starten av løsningen, $0^+$. Når vi beskriver en bryter som gir et hopp ved null og tar med selve hoppet i den deriverte, bruker vi verdien rett **før** bryteren slås på, $0^-$. [Kapittel 4](laplace-04-impulse.qmd#dirac) forklarer forskjellen. Når signalet er kontinuerlig ved null, er begge verdiene like.

### En motstand og en spole i serie

Strømmen $i(t)$ er den samme gjennom begge komponentene. Spenningsfallene over motstanden med resistans $R$ og spolen med induktans $L$ summerer seg til kildespenningen $v(t)$.

$$
\begin{aligned}
v(t)&=Ri(t)+Li'(t),\\
V(s)&=(R+sL)I(s)-L i(0).
\end{aligned}
$$

Her er $I=\mathcal L\{i\}$ og $V=\mathcal L\{v\}$. For null startstrøm oppfører spolen seg i regnestykket som en motstand med verdi $Z_L=sL$. Størrelsen $Z$ kalles **impedans**, forholdet mellom transformert spenning og strøm ved null startverdier. For en startstrøm ulik null må vi også ha med leddet $-Li(0)$. For positiv startstrøm svarer det til en spenningsstigning i strømmens retning, fra minus til pluss.
