### Hvor blir det av de ekstra faktorene?

En pol $-p$ av orden $n$ betyr at nevneren har faktoren $(s+p)^n$. Ta med alle potensene fra 1 til $n$ i oppspaltingen. Hvert ledd har sitt eget transformpar,

$$
\frac{A_k}{(s+p)^k}
\longleftrightarrow
\frac{A_k}{(k-1)!}t^{k-1}e^{-pt}.
$$

Som eksempel tar vi

$$
F(s)=\frac{2s^2+3}{s(s+1)^3}.
$$

Polen $-1$ forekommer tre ganger. Derfor skriver vi

$$
\begin{aligned}
F(s)={}&\frac As+\frac B{s+1}\\
&+\frac C{(s+1)^2}+\frac D{(s+1)^3}.
\end{aligned}
$$

Etter multiplikasjon med fellesnevneren får vi

$$
\begin{aligned}
2s^2+3={}&A(s+1)^3+Bs(s+1)^2\\
&+Cs(s+1)+Ds.
\end{aligned}
$$

Ved $s=0$ får vi $A=3$. Ved $s=-1$ får vi $-D=5$. For å finne de to siste tallene kan vi sammenligne koeffisientene foran like potenser av $s$.

- Foran $s^3$ får vi $A+B=0$, altså $B=-3$.
- Foran $s^2$ får vi $3A+2B+C=2$, altså $C=-1$.

Sett inn og les av hvert ledd. Legg særlig merke til faktoren $2!$ under $D$.

$$
f(t)=3-\left(3+t+\frac52 t^2\right)e^{-t}.
$$

### En regnehjelp for potensene

I $(s+1)^3=s^3+3s^2+3s+1$ er tallene $1,3,3,1$ en rad i Pascals trekant. Start med 1. Hver ny rad har 1 ytterst på begge sider. Inni raden legger du sammen de to tallene rett over plassen. Dette gir koeffisientene i binomialformelen

$$
\begin{aligned}
(a+b)^n&=\sum_{k=0}^n\binom nk a^{n-k}b^k,\\
\binom nk&=\frac{n!}{k!(n-k)!}.
\end{aligned}
$$

For eksempel gir femte potens

$$
\begin{aligned}
(x+1)^5={}&x^5+5x^4+10x^3\\
&+10x^2+5x+1.
\end{aligned}
$$

For en reell eksponent $\alpha$ som ikke er et ikke-negativt heltall, får vi i stedet en uendelig rekke. For $|x|<1$ er

$$
\begin{aligned}
(1+x)^\alpha={}&1+\alpha x+\frac{\alpha(\alpha-1)}{2!}x^2\\
&+\frac{\alpha(\alpha-1)(\alpha-2)}{3!}x^3+\cdots.
\end{aligned}
$$

Koeffisienten foran $x^k$ er produktet av $k$ påfølgende faktorer fra $\alpha$ ned til $\alpha-k+1$, delt på $k!$.
