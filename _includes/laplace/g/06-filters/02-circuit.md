### Velg hvor vi måler

Et passivt filter kan bygges av motstander, spoler og kondensatorer. Her står en kondensator i serie med en parallellkobling av en motstand og en spole. Vi måler utgangsspenningen over parallellkoblingen og antar at måleutstyret ikke trekker strøm.

![](/_includes/laplace/g/06-filters/filter.svg){fig-alt="Fra inngangen X går signalet gjennom kondensatoren C til utgangen Y. Motstanden R og spolen L står parallelt fra utgangen til felles retur." width=544}

Vi kan se hva kretsen gjør før vi regner. Med $s=j\omega$ er $|Z_C|=1/(\omega C)$ for kondensatoren og $|Z_L|=\omega L$ for spolen. Ved lave frekvenser er $1/(\omega C)$ stor og $\omega L$ liten. Da slipper kondensatoren lite strøm gjennom, og spolen kortslutter nesten utgangen. Ved høye frekvenser er det omvendt, og nesten hele inngangsspenningen kommer fram til utgangen.

La $X$ og $Y$ være transformene av inngangs- og utgangsspenningen. Med null startverdier er impedansene $Z_1=1/(sC)$ og $Z_2=RsL/(R+sL)$. [Spenningsdeling](laplace-04-impulse.qmd#rlc-circuit) gir

$$
\begin{aligned}
H(s)=\frac{Y(s)}{X(s)}&=\frac{Z_2}{Z_1+Z_2}\\
&=\frac{RLCs^2}{RLCs^2+Ls+R}\\
&=\frac{s^2}{s^2+s/(RC)+1/(LC)}.
\end{aligned}
$$

Setter vi $s=j\omega$, ser vi at $H(0)=0$. For store $\omega$ dominerer andregradsleddet i både teller og nevner, og $H(j\omega)$ nærmer seg 1. Dette er nettopp egenskapene vi ventet av et høypassfilter.

### Hvordan bestemmer vi dempingen?

Standardformen for dette filteret er

$$
H(s)=\frac{s^2}{s^2+2\zeta\omega_0s+\omega_0^2}.
$$

Ved å sammenligne koeffisientene finner vi den udempede egenvinkelfrekvensen $\omega_0$ og den relative dempingen $\zeta$,

$$
\omega_0=\frac{1}{\sqrt{LC}},\qquad
\zeta=\frac{1}{2\omega_0RC}.
$$

For positive komponentverdier er $\zeta>0$. Røttene i nevneren er $-\zeta\omega_0\pm\omega_0\sqrt{\zeta^2-1}$.

- Med $0<\zeta<1$ er systemet underdempet. De to komplekse polene gir avtakende svingninger.
- Med $\zeta=1$ er systemet kritisk dempet. Polene faller sammen.
- Med $\zeta>1$ er systemet overdempet. De to reelle polene gir hver sin tidskonstant.
