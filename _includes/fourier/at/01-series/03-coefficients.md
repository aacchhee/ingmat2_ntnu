### Hvor mye av hver bølge?

Vi har en periode $L$ og setter $\omega_1=2\pi/L$. Svingningene med vinkelfrekvens $n\omega_1$ får plass nøyaktig $n$ ganger i perioden. Vi kaller dem **harmoniske svingninger**. En fourierrekke består av et konstantledd og én kombinasjon av sinus og cosinus for hvert positivt heltall $n$.

$$
\begin{aligned}
s_n(x)&=a_n\cos(n\omega_1 x)\\
      &\quad+b_n\sin(n\omega_1 x),\\
f(x)&\sim\frac{a_0}{2}+\sum_{n=1}^\infty s_n(x).
\end{aligned}
$$

Tegnet $\sim$ betyr her at vi har skrevet opp den tilhørende rekken. Vi skal snart se hva summen blir i et sprang.

Er $x$ tiden i sekunder, har leddet $s_n$ frekvensen $n/L$ hertz. Når $L$ er grunnperioden, er $1/L$ **grunnfrekvensen**. Den bestemmer hvilken tone vi hører. Spiller en gitar og en fløyte samme tone, har fourierrekkene deres derfor de samme mulige frekvensene $n/L$. Mye av forskjellen i klang ligger i hvor store $a_n$ og $b_n$ er.

### Hvorfor gange med en bølge?

Tenk deg at du leter etter $\cos(2x)$ i en blanding med periode $2\pi$. Gang hele signalet med $\cos(2x)$ og ta gjennomsnittet over perioden. Produktet med $\sin(2x)$ har gjennomsnitt null. Det samme gjelder produktene med alle de andre frekvensene. Dette kalles **ortogonalitet**.

Produktet med seg selv er annerledes. Fordi $\cos^2(2x)=(1+\cos(4x))/2$, er gjennomsnittet $1/2$. Vi får altså $a_2/2$. Derfor ganger vi gjennomsnittet med to for å finne $a_2$.

Vi kan integrere over hvilken som helst hel periode $I$, for eksempel $[0,L]$ eller $[-L/2,L/2]$. For $n\ge1$ er **fourierkoeffisientene**

$$
\begin{aligned}
a_0&=\frac2L\int_I f(x)\,dx,\\
a_n&=\frac2L\int_I f(x)\cos(n\omega_1 x)\,dx,\\
b_n&=\frac2L\int_I f(x)\sin(n\omega_1 x)\,dx.
\end{aligned}
$$

Gjennomsnittet av signalet er $a_0/2$. En konstant på 3 gir dermed $a_0=6$.
