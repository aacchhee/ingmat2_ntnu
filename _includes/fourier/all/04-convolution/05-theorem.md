### Konvolusjonsteoremet

Når $f$ og $g$ er absolutt integrerbare, er
$$
\mathcal F\{f*g\}(\omega)=F(\omega)G(\omega).
$$

For å se hvorfor, hold $\lambda$ fast i integralet fra fane 4.4. Transformen av $g(t-\lambda)$ er $e^{-j\omega\lambda}G(\omega)$. Vi kan ta $G(\omega)$ utenfor integralet over $\lambda$. Resten er nettopp $F(\omega)$.

For måleren får vi
$$
H(\omega)=\frac{2\sin\omega}{\omega}
\cdot\frac1{1+j\omega}.
$$
Ved null er verdien 2. Dermed er det samlede arealet under responsen det samme som under pulsen.

### Gå motsatt vei

Hva er inversen av produktet
$$
\frac2{j\omega}\cdot\frac4{3+j\omega}\,?
$$
Det første leddet er en [hovedverdi](fourier-03-spectrum.qmd#tabell). I dette eksemplet kan vi fortsatt bruke konvolusjonsteoremet. Den første faktoren svarer til $\operatorname{sgn}(t)$ og den andre til $4u(t)e^{-3t}$. Dermed kan vi skrive svaret som konvolusjonen av de to. Integralet konvergerer fordi fortegnsfunksjonen er begrenset og eksponentialleddet er integrerbart.

Som kontroll er svaret $-4/3$ før null. Fra og med null blir det $4/3-(8/3)e^{-3t}$, siden bidraget skifter fortegn ved $\lambda=t$ når vi integrerer $4e^{-3\lambda}\operatorname{sgn}(t-\lambda)$ fra null til uendelig.
