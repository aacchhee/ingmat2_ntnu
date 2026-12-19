### I glatte stykker og ved sprang

En nyttig versjon av Dirichlets konvergensresultat er denne. Dersom vi kan dele perioden i endelig mange glatte stykker der funksjonen og den deriverte har endelige ensidige grenser, konvergerer rekken til

$$
\frac{f(x^-)+f(x^+)}2.
$$

Her er $f(x^-)$ og $f(x^+)$ grensene fra venstre og høyre. Der funksjonen er kontinuerlig, får vi $f(x)$. I en skjøt må vi også se på naboperioden. Å endre verdien i ett punkt endrer ingen av integralene.

### En annen sagtann

Definer nå $f(x)=x$ på $(-\pi,\pi)$ og gjenta med periode $2\pi$. Ved skjøtene velger vi 0. Funksjonen er odde. Dermed forsvinner $a_0$ og alle $a_n$. Delvis integrasjon gir

$$
\begin{aligned}
b_n&=\frac2\pi\int_0^\pi x\sin(nx)\,dx\\
&=\frac{2(-1)^{n+1}}n.
\end{aligned}
$$

Rekken begynner med $2\sin x-\sin(2x)+\tfrac23\sin(3x)$. Fortegnet skifter fordi $\cos(n\pi)=(-1)^n$.

### Parabelen fra fane 1.2

For $x^2$ på $[0,1)$, gjentatt med periode 1, er $a_0=2/3$. Med $k=2\pi n$ gir delvis integrasjon

$$
\begin{aligned}
a_n&=-\frac4k\int_0^1 x\sin(kx)\,dx\\
&=\frac4{k^2},\\
b_n&=-\frac2k+\frac4k\int_0^1 x\cos(kx)\,dx\\
&=-\frac2k.
\end{aligned}
$$

Dermed er $a_n=1/(\pi n)^2$ og $b_n=-1/(\pi n)$. Selv om $x^2$ er jevn på hele tallinjen, har denne utvidelsen sinusledd. Vi gjentok bare stykket fra 0 til 1. Ved heltall konvergerer rekken til $1/2$.
