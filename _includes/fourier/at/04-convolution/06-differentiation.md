### En faktor for hver derivasjon

Delvis integrasjon gir
$$
\begin{aligned}
\mathcal F\{f'\}(\omega)
&=[f(t)e^{-j\omega t}]_{-\infty}^{\infty}\\
&\quad+j\omega F(\omega).
\end{aligned}
$$

Når $f$ går mot null i begge retninger, blir grenseleddet null. For en glatt funksjon der de nødvendige integralene finnes og de lavere deriverte går mot null, gir gjentatt bruk av regelen
$$
\mathcal F\{f^{(n)}\}=(j\omega)^n F(\omega).
$$

I betydningen distribusjoner gjelder regelen også for toner. For eksempel gir den tredje tidsderiverte av $\cos(2t)$ transformen
$$
-j\omega^3\pi[\delta(\omega-2)+\delta(\omega+2)].
$$
Sjekk ved å derivere tre ganger først. Du skal få $8\sin(2t)$.

Faktoren $j\omega$ har lengde $|\omega|$. Derivasjon forsterker derfor raske svingninger mer enn langsomme. Den deriverte av $\sin t+0{,}01\sin(50t)$ er $\cos t+0{,}5\cos(50t)$. Rask støy i en måling blir altså mye tydeligere når vi deriverer.

### To kurver fra samme gausspuls

Sett $q(t)=e^{-t^2}$. Da er $Q(\omega)=\sqrt{\pi}\,e^{-\omega^2/4}$. Fordi $q'(t)=-2te^{-t^2}$, er transformen av denne odde funksjonen $j\omega Q(\omega)$.

For $t^2e^{-t^2}$ deriverer vi en gang til. Fra $q''=(4t^2-2)q$ får vi $t^2q=(q''+2q)/4$. Dermed er transformen
$$
\frac{2-\omega^2}{4}\sqrt{\pi}\,e^{-\omega^2/4}.
$$
Ved null er svaret positivt, slik arealet under en positiv kurve må være.

Når du møter en ny funksjon, del den først i ledd og se etter [kjente par](fourier-03-spectrum.qmd#pairs). Sjekk så forskyvning, derivasjon og dualitet. En differensialligning kan på denne måten bli en algebraisk ligning i frekvens.

Måleren i fane 4.4 kan beskrives med $y'+y=f$. Derivasjonsregelen gir $(1+j\omega)Y=F$. Dermed er $Y=HF$ med $H(\omega)=1/(1+j\omega)$, og impulsresponsen er $h(t)=u(t)e^{-t}$. En motstand og en kondensator i serie med $RC=1$ s gir samme ligning når $f$ er kildespenningen og $y$ er spenningen over kondensatoren.

**Valgfri sammenligning.** Har du startverdier ved $t=0$, er laplacetransformen ofte mer praktisk fordi startverdiene inngår direkte i derivasjonsregelen.
