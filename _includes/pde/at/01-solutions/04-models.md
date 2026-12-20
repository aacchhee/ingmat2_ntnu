### Eksempler på partielle differensialligninger

#### Transportligningen

$$
u_t + a(x,t)u_x = f(x,t)
$$

er lineær og førsteordens. Hastigheten $a(x,t)$ og kildeleddet $f(x,t)$ er gitt og er uavhengige av $u$. Når $f=0$ og hastigheten er konstant, kan vi sammenligne med [1.2](#transport). Flytter vi $c u_x$ til venstre i $u_t=c u_x$, får vi $u_t-c u_x=0$. Altså er $a=-c$.

#### Schrödingers ligning

$$
i\hbar u_t = -\frac{\hbar^2}{2m} u_{xx} + V(x)u
$$
er lineær og andreordens. Her er $\hbar$ en reell konstant, $m$ en positiv masse og $i$ den imaginære enheten. Funksjonen $u$ kan ha komplekse verdier.

#### Klein–Gordon-ligningen

$$
u_{tt} - u_{xx} + u = 0
$$

er lineær og andreordens.

#### Sine–Gordon-ligningen

$$
u_{tt} - u_{xx} + \sin u = 0
$$

er andreordens, men ikke-lineær, siden $\sin u$ er en ikke-lineær funksjon av $u$.

#### Den biharmoniske ligningen

$$
u_{xxxx} + 2u_{xxyy} + u_{yyyy} = 0
$$

er lineær og fjerdeordens. Vi får faktoren 2 ved å bruke $\Delta u=u_{xx}+u_{yy}$ to ganger. For en glatt funksjon er de to blandede deriverte $u_{xxyy}$ og $u_{yyxx}$ like.

#### Korteweg–de Vries-ligningen

$$
u_t + uu_x + u_{xxx} = 0
$$

er ikke-lineær pga. leddet $uu_x$ (som er kvadratisk) og tredjeordens pga. leddet $u_{xxx}$.

#### Eikonalligningen

$$
||\nabla u|| = 1
$$

som kan skrives som
$$
u_x^2 + u_y^2 = 1,
$$

er førsteordens og ikke-lineær, siden $u_x$ og $u_y$ begge opphøyes i andre potens.
