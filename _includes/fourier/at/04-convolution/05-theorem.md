### Konvolusjonsteoremet

Når $f$ og $h$ er absolutt integrerbare, er
$$
\mathcal F\{f*h\}(\omega)=F(\omega)H(\omega).
$$

For å se hvorfor, hold $\lambda$ fast i integralet fra fane 4.4. Transformen av $h(t-\lambda)$ er $e^{-j\omega\lambda}H(\omega)$. Vi kan ta $H(\omega)$ utenfor integralet over $\lambda$. Resten er nettopp $F(\omega)$.

Pulsen har $F(\omega)=2\sin(\omega)/\omega$, og måleren har $H(\omega)=1/(1+j\omega)$. Utslaget har derfor transformen
$$
Y(\omega)=\frac{2\sin\omega}{\omega}
\cdot\frac1{1+j\omega}.
$$
Ved null er verdien 2. Dermed er det samlede arealet under utslaget det samme som under pulsen.

Lengden $|H(\omega)|=1/\sqrt{1+\omega^2}$ er nær 1 når $|\omega|$ er mye mindre enn 1 rad/s, og liten når $|\omega|$ er mye større. Måleren er altså et lavpassfilter. De bratte kantene på pulsen krever høye frekvenser, og disse dempes. Derfor stiger og synker utslaget gradvis, og det varer en stund etter at pulsen er over.

### Gå motsatt vei

Hva er inversen av produktet
$$
\frac2{j\omega}\cdot\frac4{3+j\omega}\,?
$$
Det første leddet er en [hovedverdi](fourier-03-spectrum.qmd#impulse-step). I dette eksemplet kan vi fortsatt bruke konvolusjonsteoremet. Den første faktoren svarer til $\operatorname{sgn}(t)$ og den andre til $4u(t)e^{-3t}$. Dermed kan vi skrive svaret som konvolusjonen av de to. Integralet konvergerer fordi fortegnsfunksjonen er begrenset og eksponentialleddet er integrerbart.

Som kontroll er svaret $-4/3$ før null. Fra og med null blir det $4/3-(8/3)e^{-3t}$, siden bidraget skifter fortegn ved $\lambda=t$ når vi integrerer $4e^{-3\lambda}\operatorname{sgn}(t-\lambda)$ fra null til uendelig.
