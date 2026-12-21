I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake resultatet. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. En enkel pol

Hver enkel pol gir ett ledd i løsningen. I fane 3.2 ga for eksempel polen $-1$ leddet $-2e^{-t}$. Fullfør `ledd(A, p, t)` slik at den returnerer verdien av $Ae^{-pt}$ som et tall. Det er den inverse transformen av $A/(s+p)$, fra raden med $e^{-at}$ i [tabellen i fane 1.2](laplace-01-transform.qmd#pairs). Polen er $-p$. Bruk `math.exp`. Her er $p\ge 0$ og $t\ge 0$. For eksempel skal `ledd(3, 2, 0.5)` gi $3e^{-1}\approx 1{,}104$.

```{.py-exercise}
#| label: laplace-inverse-simple-pole
#| caption: En enkel pol
#| task: "Hver enkel pol gir ett ledd i løsningen. I fane 3.2 ga for eksempel polen -1 leddet -2e^(-t). Fullfør ledd(A, p, t) slik at den returnerer verdien av A·e^(-p·t) som et tall. Det er den inverse transformen av A/(s+p), fra raden med e^(-at) i tabellen i fane 1.2. Polen er -p. Bruk math.exp. Her er p ≥ 0 og t ≥ 0. For eksempel skal ledd(3, 2, 0.5) gi 3e^(-1) ≈ 1,104."
import math

def ledd(A, p, t):
    # Bruk formelen og returner tallet.
    pass

## TESTS ##
check(ledd(3, 2, 0.5), 1.103638323514327, 'ledd(3, 2, 0.5) skal gi 3e^(-1) ≈ 1.104. Polen er -p, så eksponenten er -p·t, med minus og med både p og t.')
check(ledd(-2, 1, 1), -0.7357588823428847, 'ledd(-2, 1, 1) skal gi -2e^(-1) ≈ -0.7358. Det er leddet -2e^(-t) fra fane 3.2 ved t = 1.')
all((check(v, forventet, 'Ved t = 0 er e^0 = 1. Derfor skal ledd(2, 1, 0) gi 2 og ledd(-1, 0.5, 0) gi -1. Husk faktoren A foran.') for v, forventet in ((ledd(2, 1, 0), 2), (ledd(-1, 0.5, 0), -1), (ledd(5, 3, 0), 5))))
check(ledd(-1, 0.5, 2), -0.36787944117144233, 'ledd(-1, 0.5, 2) skal gi -e^(-0.5·2) = -e^(-1) ≈ -0.3679.')
all((check(v, forventet, 'ledd(4, 2, 0.25) skal gi 4e^(-0.5) ≈ 2.426, og ledd(3, 0, 5) skal gi 3. Polen 0 gir et konstant ledd, som 3/s i fane 3.2.') for v, forventet in ((ledd(4, 2, 0.25), 2.4261226388505337), (ledd(3, 0, 5), 3))))

## RIGHT ##
import math

def ledd(A, p, t):
    return A*math.exp(-p*t)

## WRONG ##
import math

def ledd(A, p, t):
    return A*math.exp(p*t)
```
#### 2. Summen av leddene

Når polene er ulike, er tidsfunksjonen en sum med ett ledd for hver pol. Fra fane 3.2 har vi

$$
F(s)=\sum_i\frac{A_i}{s+p_i},\qquad f(t)=\sum_i A_ie^{-p_it}.
$$

Fullfør `tidsfunksjon(A, p, t)` slik at den returnerer $f(t)$ som et tall. Her er `A` en liste med koeffisientene $A_i$, og `p` er en like lang liste med tallene $p_i$. Her er alle koeffisientene og polene reelle. Polene er altså $-p_i$. Lag en variabel for summen som starter på 0. Gå gjennom plassene med `for i in range(len(A)):`, og legg til leddet $A_ie^{-p_it}$ for hver plass. Bruk `math.exp`. Returner summen etter løkken. For eksempel gir løsningen $y(t)=3-2e^{-t}+e^{-3t}$ fra fane 3.2 listene `A = [3, -2, 1]` og `p = [0, 1, 3]`. Da skal `tidsfunksjon([3, -2, 1], [0, 1, 3], 0)` gi startverdien $3-2+1=2$. Ved $t=1$ skal svaret bli $3-2e^{-1}+e^{-3}\approx 2{,}314$.

```{.py-exercise}
#| label: laplace-inverse-time-function
#| caption: Summen av leddene
#| task: "Når polene er ulike, er tidsfunksjonen en sum med ett ledd for hver pol. Fra fane 3.2 har vi F(s) = sum av A_i/(s+p_i) og f(t) = sum av A_i·e^(-p_i·t). Fullfør tidsfunksjon(A, p, t) slik at den returnerer f(t) som et tall. Her er A en liste med koeffisientene A_i, og p er en like lang liste med tallene p_i. Her er alle koeffisientene og polene reelle. Polene er altså -p_i. Lag en variabel for summen som starter på 0. Gå gjennom plassene med for i in range(len(A)):, og legg til leddet A_i·e^(-p_i·t) for hver plass. Bruk math.exp. Returner summen etter løkken. For eksempel gir løsningen y(t) = 3 - 2e^(-t) + e^(-3t) fra fane 3.2 listene A = [3, -2, 1] og p = [0, 1, 3]. Da skal tidsfunksjon([3, -2, 1], [0, 1, 3], 0) gi startverdien 3 - 2 + 1 = 2. Ved t = 1 skal svaret bli 3 - 2e^(-1) + e^(-3) ≈ 2,314."
import math

def tidsfunksjon(A, p, t):
    # Start med summen 0.
    # Gå gjennom alle plassene og legg til ett ledd for hver pol.
    # Returner summen etter løkken.
    pass

## TESTS ##
check(tidsfunksjon([3, -2, 1], [0, 1, 3], 0), 2, 'tidsfunksjon([3, -2, 1], [0, 1, 3], 0) skal gi 3 - 2 + 1 = 2, startverdien y(0) fra fane 3.2. Ved t = 0 er hver eksponentialfunksjon lik 1. Legger du til alle leddene, og står return etter løkken, ikke inni den?')
check(tidsfunksjon([3, -2, 1], [0, 1, 3], 1), 2.3140281860249794, 'tidsfunksjon([3, -2, 1], [0, 1, 3], 1) skal gi 3 - 2e^(-1) + e^(-3) ≈ 2.314. Polen -p[i] gir leddet A[i]·e^(-p[i]·t), med minus i eksponenten.')
check(tidsfunksjon([1, -1], [1, 2], 0.5), 0.2386512185411911, 'tidsfunksjon([1, -1], [1, 2], 0.5) skal gi e^(-0.5) - e^(-1) ≈ 0.2387. Listene kan ha et annet antall ledd enn tre.')
all((check(v, forventet, 'tidsfunksjon([5], [2], 0.1) skal gi 5e^(-0.2) ≈ 4.094, og tidsfunksjon([2, 0.5, -1, 4], [0.5, 1, 2, 4], 0.25) skal gi ≈ 3.019. Bruk len(A), så løkken virker for alle lengder.') for v, forventet in ((tidsfunksjon([5], [2], 0.1), 4.093653765389909), (tidsfunksjon([2, 0.5, -1, 4], [0.5, 1, 2, 4], 0.25), 3.0193813016780293))))
check(tidsfunksjon([2, 0.5, -1, 4], [4, 2, 1, 0], 10), 3.9999546011008142, 'tidsfunksjon([2, 0.5, -1, 4], [4, 2, 1, 0], 10) skal gi omtrent 3.99995. Etter lang tid er leddene med p > 0 små. Bare det siste leddet, med p = 0, er igjen, slik løsningen i fane 3.2 nærmer seg 3. Tar løkken med det siste leddet i listene?')

## RIGHT ##
import math

def tidsfunksjon(A, p, t):
    summen = 0
    for i in range(len(A)):
        summen = summen + A[i]*math.exp(-p[i]*t)
    return summen

## WRONG ##
import math

def tidsfunksjon(A, p, t):
    summen = 0
    for i in range(len(A)):
        summen = A[i]*math.exp(-p[i]*t)
    return summen
```
#### 3. Dekk til en pol

I fane 3.2 finner vi koeffisientene ved å sette $s$ lik én pol om gangen. La nevneren være et produkt av faktorer $s-q_j$ med ulike reelle poler $q_j$, og la $N(s)$ være telleren. Da er koeffisienten foran $1/(s-q_i)$

$$
A_i=\frac{N(q_i)}{\prod_{j\neq i}(q_i-q_j)}.
$$

Vi dekker altså til faktoren $s-q_i$ og setter $s=q_i$ i resten av brøken. Fullfør `dekk_til(N, poler, i)` slik at den returnerer $A_i$ som et tall. Her er `poler` en liste med minst to ulike poler, slik at $q_j$ er `poler[j]`. Tallet `i` er plassen til polen vi ser på. Python teller plassene fra 0. `N` er verdien $N(q_i)$ av telleren i denne polen. Lag en variabel `produkt` som starter på 1. Gå gjennom plassene `j` med en `for`-løkke over `range(len(poler))`. Hopp over `j == i` med en `if`, og gang ellers `produkt` med `poler[i] - poler[j]`. Returner til slutt `N` delt på produktet. For eksempel har $Y(s)$ i fane 3.2 polene `[0, -1, -3]` og telleren $2s^2+7s+9$. For polen $-1$ på plass 1 er $N(-1)=2-7+9=4$, og resten av nevneren er $(-1-0)(-1+3)=-2$. Derfor skal `dekk_til(4, [0, -1, -3], 1)` gi $-2$. Det er $B$ i tabellen i fane 3.2.

```{.py-exercise}
#| label: laplace-inverse-cover-up
#| caption: Dekk til en pol
#| task: "I fane 3.2 finner vi koeffisientene ved å sette s lik én pol om gangen. La nevneren være et produkt av faktorer s - q_j med ulike reelle poler q_j, og la N(s) være telleren. Da er koeffisienten foran 1/(s - q_i) lik A_i = N(q_i) delt på produktet av (q_i - q_j) for alle j ulik i. Vi dekker altså til faktoren s - q_i og setter s = q_i i resten av brøken. Fullfør dekk_til(N, poler, i) slik at den returnerer A_i som et tall. Her er poler en liste med minst to ulike poler, slik at q_j er poler[j]. Tallet i er plassen til polen vi ser på. Python teller plassene fra 0. N er verdien N(q_i) av telleren i denne polen. Lag en variabel produkt som starter på 1. Gå gjennom plassene j med en for-løkke over range(len(poler)). Hopp over j == i med en if, og gang ellers produkt med poler[i] - poler[j]. Returner til slutt N delt på produktet. For eksempel har Y(s) i fane 3.2 polene [0, -1, -3] og telleren 2s^2 + 7s + 9. For polen -1 på plass 1 er N(-1) = 2 - 7 + 9 = 4, og resten av nevneren er (-1 - 0)(-1 + 3) = -2. Derfor skal dekk_til(4, [0, -1, -3], 1) gi -2. Det er B i tabellen i fane 3.2."
def dekk_til(N, poler, i):
    # Start med produktet 1.
    # Gå gjennom alle de andre polene og gang inn én faktor for hver.
    # Returner telleren delt på produktet.
    pass

## TESTS ##
check(dekk_til(4, [0, -1, -3], 1), -2, 'dekk_til(4, [0, -1, -3], 1) skal gi 4/((-1 - 0)(-1 + 3)) = -2, som B i fane 3.2. Hopper du over polen selv, og trekker du hver av de andre polene fra poler[i]?')
all((check(v, forventet, 'dekk_til(9, [0, -1, -3], 0) skal gi 9/((0 + 1)(0 + 3)) = 3, og dekk_til(6, [0, -1, -3], 2) skal gi 6/((-3 - 0)(-3 + 1)) = 1. Det er A og C i tabellen i fane 3.2.') for v, forventet in ((dekk_til(9, [0, -1, -3], 0), 3), (dekk_til(6, [0, -1, -3], 2), 1))))
all((check(v, forventet, '1/((s + 1)(s + 3)) = 0.5/(s + 1) - 0.5/(s + 3). Derfor skal dekk_til(1, [-1, -3], 0) gi 1/(-1 + 3) = 0.5 og dekk_til(1, [-1, -3], 1) gi 1/(-3 + 1) = -0.5. Rekkefølgen i hver faktor er poler[i] - poler[j], og du deler N på produktet.') for v, forventet in ((dekk_til(1, [-1, -3], 0), 0.5), (dekk_til(1, [-1, -3], 1), -0.5))))
check(dekk_til(12, [0, -1, -2, -4], 3), -0.5, 'dekk_til(12, [0, -1, -2, -4], 3) skal gi 12/((-4 - 0)(-4 + 1)(-4 + 2)) = -0.5. Ta med alle de andre polene, uansett hvor mange det er.')
all((check(v, forventet, 'dekk_til(1, [-0.5, 1.5], 0) skal gi 1/(-0.5 - 1.5) = -0.5, og dekk_til(1, [-0.5, 1.5], 1) skal gi 1/(1.5 + 0.5) = 0.5. Svaret kan være et desimaltall, så del med /.') for v, forventet in ((dekk_til(1, [-0.5, 1.5], 0), -0.5), (dekk_til(1, [-0.5, 1.5], 1), 0.5))))

## RIGHT ##
def dekk_til(N, poler, i):
    produkt = 1
    for j in range(len(poler)):
        if j != i:
            produkt = produkt*(poler[i] - poler[j])
    return N/produkt

## WRONG ##
def dekk_til(N, poler, i):
    produkt = 1
    for j in range(len(poler)):
        if j != i:
            produkt = produkt*(poler[j] - poler[i])
    return N/produkt
```
#### 4. Gjentatte poler

En gjentatt pol gir flere ledd i løsningen. I fane 3.3 gir en pol $-p$ av orden $n$ ett ledd for hver potens $k=1,\ldots,n$ av $s+p$. Hvert ledd har sitt eget transformpar,

$$
\frac{A_k}{(s+p)^k}\longleftrightarrow\frac{A_k}{(k-1)!}t^{k-1}e^{-pt}.
$$

Funksjonen `gjentatt_pol(A, p, t)` skal legge sammen disse leddene ved tiden $t\ge 0$ og returnere summen som et tall. Listen `A` inneholder $A_1,\ldots,A_n$. Python teller plassene fra 0, så $A_k$ står på plass `A[k-1]`. Løkken går gjennom $k=1,\ldots,n$, og `math.factorial(m)` gir $m!$. Men koden gir feil svar. I fane 3.3 har $F(s)$ for eksempel leddene $-3/(s+1)-1/(s+1)^2-5/(s+1)^3$ for polen $-1$. Da skal `gjentatt_pol([-3, -1, -5], 1, 1)` gi $(-3-1-\tfrac52)e^{-1}\approx-2{,}391$, men koden gir omtrent $-1{,}594$. Også `gjentatt_pol([1], 2, 0)` blir feil. Koden gir 0, men $1/(s+2)$ gir $e^{-2t}$, som er 1 ved $t=0$. Endre linjen som regner ut `leddet`, slik at den følger transformparet over.

```{.py-exercise}
#| label: laplace-inverse-repeated-pole
#| caption: Gjentatte poler
#| task: "En gjentatt pol gir flere ledd i løsningen. I fane 3.3 gir en pol -p av orden n ett ledd for hver potens k = 1, ..., n av s + p. Hvert ledd har sitt eget transformpar: A_k/(s+p)^k svarer til A_k/(k-1)! · t^(k-1) · e^(-pt). Funksjonen gjentatt_pol(A, p, t) skal legge sammen disse leddene ved tiden t ≥ 0 og returnere summen som et tall. Listen A inneholder A_1, ..., A_n. Python teller plassene fra 0, så A_k står på plass A[k-1]. Løkken går gjennom k = 1, ..., n, og math.factorial(m) gir m!. Men koden gir feil svar. I fane 3.3 har F(s) for eksempel leddene -3/(s+1) - 1/(s+1)^2 - 5/(s+1)^3 for polen -1. Da skal gjentatt_pol([-3, -1, -5], 1, 1) gi (-3 - 1 - 5/2)e^(-1) ≈ -2,391, men koden gir omtrent -1,594. Også gjentatt_pol([1], 2, 0) blir feil. Koden gir 0, men 1/(s+2) gir e^(-2t), som er 1 ved t = 0. Endre linjen som regner ut leddet, slik at den følger transformparet over."
import math

def gjentatt_pol(A, p, t):
    # A[0] er A_1, A[1] er A_2, og så videre.
    summen = 0
    for k in range(1, len(A) + 1):
        leddet = A[k-1]*t**k/math.factorial(k)*math.exp(-p*t)
        summen = summen + leddet
    return summen

## TESTS ##
check(gjentatt_pol([-3, -1, -5], 1, 1), -2.3912163676143754, 'gjentatt_pol([-3, -1, -5], 1, 1) skal gi (-3 - 1 - 5/2)·e^(-1) ≈ -2.391, som i fane 3.3. Hvilken potens av t og hvilket fakultet hører til 1/(s+p)^k? Sammenlign med transformparet.')
all((check(v, forventet, 'Ved t = 0 skal bare leddet med A_1 bidra, så gjentatt_pol([-3, -1, -5], 1, 0) skal gi -3. En enkel pol gir A_1·e^(-pt), så gjentatt_pol([4], 0.5, 2) skal gi 4e^(-1) ≈ 1.472.') for v, forventet in ((gjentatt_pol([1], 2, 0), 1), (gjentatt_pol([-3, -1, -5], 1, 0), -3), (gjentatt_pol([4], 0.5, 2), 1.4715177646857693))))
check(gjentatt_pol([0, 1], 1, 0.5), 0.3032653298563167, 'gjentatt_pol([0, 1], 1, 0.5) skal gi 0.5e^(-0.5) ≈ 0.3033. 1/(s+1)^2 gir t·e^(-t), som i fane 3.1, altså første potens av t for k = 2.')
all((check(v, forventet, '6/(s+2)^4 gir 6/3!·t^3·e^(-2t) = t^3·e^(-2t). Derfor skal gjentatt_pol([0, 0, 0, 6], 2, 1) gi e^(-2) ≈ 0.1353.') for v, forventet in ((gjentatt_pol([0, 0, 0, 6], 2, 1), 0.1353352832366127), (gjentatt_pol([1, 1, 1, 1, 1], 1, 0.5), 0.9998278843700441))))
check(gjentatt_pol([-3, -1, -5], 1, 2), -2.0300292485491904, 'gjentatt_pol([-3, -1, -5], 1, 2) skal gi (-3 - 2 - 5·2^2/2!)·e^(-2) = -15e^(-2) ≈ -2.030. Husk 2! under leddet med t^2.')

## RIGHT ##
import math

def gjentatt_pol(A, p, t):
    # A[0] er A_1, A[1] er A_2, og så videre.
    summen = 0
    for k in range(1, len(A) + 1):
        leddet = A[k-1]*t**(k-1)/math.factorial(k-1)*math.exp(-p*t)
        summen = summen + leddet
    return summen

## WRONG ##
import math

def gjentatt_pol(A, p, t):
    # A[0] er A_1, A[1] er A_2, og så videre.
    summen = 0
    for k in range(1, len(A) + 1):
        leddet = A[k-1]*t**(k-1)/math.factorial(k)*math.exp(-p*t)
        summen = summen + leddet
    return summen
```
#### 5. Et komplekst polpar

Et par komplekskonjugerte poler kan gi en svingning i løsningen. Den dempes når realdelen er negativ og har konstant amplitude når realdelen er null. Andregradsfaktoren $(s+a)^2+w^2$ har de to komplekse polene $z=-a+jw$ og $\bar z=-a-jw$. I fane 3.4 bruker vi dem hver for seg. Funksjonen `svingeledd(B, C, a, w, t)` skal regne ut den inverse transformen av

$$
\frac{Bs+C}{(s+a)^2+w^2}
$$

i alle tidspunktene i NumPy-arrayen `t`. Den skal returnere en NumPy-array med reelle tall, like lang som `t`. Her er $a\ge 0$ og $w>0$. Programmet regner som i fane 3.4. Det dekker til faktoren $s-z$ og setter $s=z$. Det gir $B_1=(Bz+C)/(z-\bar z)$. Tidsfunksjonen er da

$$
B_1e^{zt}+\overline{B_1}e^{\bar zt}.
$$

I Python skrives $j$ som `1j`, og `np.conj` gir det konjugerte tallet. Men koden gir bare cosinusdelen av svaret. I fane 3.4 har leddet $(-s+4)/(s^2+4s+13)$ for eksempel $B=-1$, $C=4$, $a=2$ og $w=3$. Det gir tidsfunksjonen $e^{-2t}\bigl(-\cos(3t)+2\sin(3t)\bigr)$. Ved $t=\pi/6$ er $3t=\pi/2$, så svaret er $2e^{-\pi/3}\approx 0{,}702$. Derfor skal `svingeledd(-1, 4, 2, 3, np.array([0, np.pi/6]))` gi omtrent `[-1, 0.702]`, men koden gir omtrent `[-1, 0]`. Summen av de to leddene skal være reell. Skriv gjerne ut `f.imag` før `return` og se om den er null. Endre programmet slik at det følger formelen over.

```{.py-exercise}
#| label: laplace-inverse-damped-oscillation
#| caption: Et komplekst polpar
#| task: "Et par komplekskonjugerte poler kan gi en svingning i løsningen. Den dempes når realdelen er negativ og har konstant amplitude når realdelen er null. Andregradsfaktoren (s+a)^2 + w^2 har de to komplekse polene z = -a + jw og z̄ = -a - jw. I fane 3.4 bruker vi dem hver for seg. Funksjonen svingeledd(B, C, a, w, t) skal regne ut den inverse transformen av (Bs + C)/((s+a)^2 + w^2) i alle tidspunktene i NumPy-arrayen t. Den skal returnere en NumPy-array med reelle tall, like lang som t. Her er a ≥ 0 og w > 0. Programmet regner som i fane 3.4. Det dekker til faktoren s - z og setter s = z. Det gir B_1 = (Bz + C)/(z - z̄). Tidsfunksjonen er da B_1·e^(zt) + konj(B_1)·e^(z̄t), der konj betyr det konjugerte tallet. I Python skrives j som 1j, og np.conj gir det konjugerte tallet. Men koden gir bare cosinusdelen av svaret. I fane 3.4 har leddet (-s + 4)/(s^2 + 4s + 13) for eksempel B = -1, C = 4, a = 2 og w = 3. Det gir tidsfunksjonen e^(-2t)(-cos(3t) + 2sin(3t)). Ved t = π/6 er 3t = π/2, så svaret er 2e^(-π/3) ≈ 0,702. Derfor skal svingeledd(-1, 4, 2, 3, np.array([0, np.pi/6])) gi omtrent [-1, 0.702], men koden gir omtrent [-1, 0]. Summen av de to leddene skal være reell. Skriv gjerne ut f.imag før return og se om den er null. Endre programmet slik at det følger formelen over."
import numpy as np

def svingeledd(B, C, a, w, t):
    z = -a + 1j*w
    # Dekk til faktoren s - z og sett s = z.
    B1 = (B*z + C)/(z - np.conj(z))
    ledd = B1*np.exp(z*t)
    konjugert_ledd = B1*np.exp(np.conj(z)*t)
    f = ledd + konjugert_ledd
    return f.real

## TESTS ##
all(check(svingeledd(-1, 4, 2, 3, np.array([0, np.pi / 6])), [-1, 2 * np.exp(-np.pi / 3)], 'svingeledd(-1, 4, 2, 3, np.array([0, np.pi/6])) skal gi to tall, omtrent [-1, 0.702]. Ved t = π/6 gir e^(-2t)(-cos(3t) + 2sin(3t)) verdien 2e^(-π/3). Summen av de to leddene skal være reell. Skriv ut f.imag, og sammenlign leddet fra den konjugerte polen med formelen i oppgaveteksten.') for np in [__import__('numpy')])
all(check(svingeledd(-1, 4, 2, 3, np.linspace(0, 4, 401)), np.exp(-2 * np.linspace(0, 4, 401)) * (-np.cos(3 * np.linspace(0, 4, 401)) + 2 * np.sin(3 * np.linspace(0, 4, 401))), 'Med t = np.linspace(0, 4, 401) skal svingeledd(-1, 4, 2, 3, t) gi 401 tall lik e^(-2t)(-cos(3t) + 2sin(3t)), kurven fra fane 3.4.') for np in [__import__('numpy')])
all(check(svingeledd(0, 3, 1, 3, np.linspace(0, 3, 31)), np.exp(-np.linspace(0, 3, 31)) * np.sin(3 * np.linspace(0, 3, 31)), 'svingeledd(0, 3, 1, 3, t) skal gi e^(-t)·sin(3t), fra raden b/((s+a)^2 + b^2) i tabellen i fane 1.2.') for np in [__import__('numpy')])
all(check(svingeledd(1, 5, 1, 2, np.linspace(0, 3, 31)), np.exp(-np.linspace(0, 3, 31)) * (np.cos(2 * np.linspace(0, 3, 31)) + 2 * np.sin(2 * np.linspace(0, 3, 31))), 'svingeledd(1, 5, 1, 2, t) skal gi e^(-t)(cos(2t) + 2sin(2t)), fordi s + 5 = (s + 1) + 2·2.') for np in [__import__('numpy')])
all(all((check(svingeledd(2, 0, 0, 1, t), 2 * np.cos(t), 'Når C = a·B, er det ikke noe sinusledd. Da skal svingeledd(2, 0, 0, 1, t) gi 2cos(t), og svingeledd(1, 2, 2, 3, t) skal gi e^(-2t)·cos(3t). Begge skal gi B ved t = 0.') and check(svingeledd(1, 2, 2, 3, t), np.exp(-2 * t) * np.cos(3 * t)) for t in [np.linspace(0, 5, 51)])) for np in [__import__('numpy')])

## RIGHT ##
import numpy as np

def svingeledd(B, C, a, w, t):
    z = -a + 1j*w
    # Dekk til faktoren s - z og sett s = z.
    B1 = (B*z + C)/(z - np.conj(z))
    ledd = B1*np.exp(z*t)
    konjugert_ledd = np.conj(B1)*np.exp(np.conj(z)*t)
    f = ledd + konjugert_ledd
    return f.real

## WRONG ##
import numpy as np

def svingeledd(B, C, a, w, t):
    z = -a + 1j*w
    # Dekk til faktoren s - z og sett s = z.
    B1 = (B*z + C)/(z - np.conj(z))
    ledd = B1*np.exp(z*t)
    konjugert_ledd = np.conj(B1)*np.exp(z*t)
    f = ledd + konjugert_ledd
    return f.real
```
### 6. Feilsøking – En løsning som starter feil {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet spalter $Y(s)=(2s^2+7s+9)/(s(s+1)(s+3))$ fra fane 3.2 i delbrøker. Det finner én koeffisient om gangen, slik som i tabellen der. Løsningen skal starte i $y(0)=2$ med stigning $y'(0)=-1$ og nærme seg 3 etter lang tid. Sluttverdien stemmer, men starten gjør det ikke. Finn ut hvorfor bare den første koeffisienten blir riktig. Kjør også med 9 som teller. Det svarer til samme ligning med begge startverdiene lik null. Da skal utskriften vise $y(0)=0$ og $y'(0)=0$.

```{.pyodide-python}
#| label: laplace-inverse-debug
#| task: "Programmet spalter Y(s)=(2s^2+7s+9)/(s(s+1)(s+3)) fra fane 3.2 i delbrøker. Det finner én koeffisient om gangen, slik som i tabellen der. Løsningen skal starte i y(0)=2 med stigning y'(0)=-1 og nærme seg 3 etter lang tid. Sluttverdien stemmer, men starten gjør det ikke. Finn ut hvorfor bare den første koeffisienten blir riktig. Kjør også med 9 som teller. Det svarer til samme ligning med begge startverdiene lik null. Da skal utskriften vise y(0)=0 og y'(0)=0. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
import math

# Y(s) = (2s^2+7s+9)/(s(s+1)(s+3)) fra fane 3.2
def delbrok_koeff(p, q, r):
    # Ganger vi Y med s+p, står s+q og s+r igjen i nevneren.
    s = p
    return (2*s**2 + 7*s + 9)/((s+q)*(s+r))

k0 = delbrok_koeff(0, 1, 3)
k1 = delbrok_koeff(1, 0, 3)
k3 = delbrok_koeff(3, 0, 1)

def delbrok_y(t):
    return k0 + k1*math.exp(-t) + k3*math.exp(-3*t)

print("Koeffisienter:", k0, k1, k3)
print("y(0) =", delbrok_y(0))
print("y'(0) =", -k1 - 3*k3)
print(f"y(10) = {delbrok_y(10):.3f}")
```
