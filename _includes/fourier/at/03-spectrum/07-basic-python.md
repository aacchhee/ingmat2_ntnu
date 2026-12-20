I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Lengde og vinkel

Fullfør `polar(z)`, som finner lengden og vinkelen til et komplekst tall $z$. Med dem kan vi skrive $z=re^{jv}$, som i fane 3.1. Lengden $r=|z|$ er lengden av pilen fra origo til $z$. Vinkelen $v$ er i radianer og måles fra den positive reelle aksen mot klokken. Returner et par `(r, v)` med to reelle tall. Bruk `abs(z)` for lengden og `math.atan2(z.imag, z.real)` for vinkelen. Her er `z.real` realdelen og `z.imag` imaginærdelen. Med `atan2` havner vinkelen i riktig kvadrant, mellom $-\pi$ og $\pi$. For eksempel peker $-3j$ rett ned. Da skal `polar(-3j)` gi lengden 3 og vinkelen $-\pi/2\approx-1{,}571$.

```{.py-exercise}
#| label: fourier-spectrum-polar-form
#| caption: Lengde og vinkel
#| task: "Fullfør polar(z), som finner lengden og vinkelen til et komplekst tall z. Med dem kan vi skrive z = r·e^(jv), som i fane 3.1. Lengden r = |z| er lengden av pilen fra origo til z. Vinkelen v er i radianer og måles fra den positive reelle aksen mot klokken. Returner et par (r, v) med to reelle tall. Bruk abs(z) for lengden og math.atan2(z.imag, z.real) for vinkelen. Her er z.real realdelen og z.imag imaginærdelen. Med atan2 havner vinkelen i riktig kvadrant, mellom -π og π. For eksempel peker -3j rett ned. Da skal polar(-3j) gi lengden 3 og vinkelen -π/2 ≈ -1,571."
import math

def polar(z):
    # Finn lengden av pilen.
    # Finn vinkelen med riktig kvadrant.
    # Returner lengden og vinkelen som et par.
    pass

## TESTS ##
assert (lambda p, r, v: (isinstance(p, (tuple, list)) or getattr(p, 'shape', None) == (2,)) and len(p) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) for x in p) and abs(p[0] - r) < 1e-8 and abs(p[1] - v) < 1e-8)(polar(-3j), 3, -__import__('math').pi/2), "polar(-3j) skal gi paret (3, -π/2), altså lengde 3 og vinkel -1.571. Pilen for -3j peker rett ned. Returner lengden først og vinkelen etterpå."
assert (lambda p, r, v: (isinstance(p, (tuple, list)) or getattr(p, 'shape', None) == (2,)) and len(p) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) for x in p) and abs(p[0] - r) < 1e-8 and abs(p[1] - v) < 1e-8)(polar(-1+1j), 2**0.5, 3*__import__('math').pi/4), "polar(-1+1j) skal gi lengden √2 ≈ 1.414 og vinkelen 3π/4 ≈ 2.356. Pilen peker opp mot venstre. math.atan(z.imag/z.real) gir feil kvadrant her. Bruk math.atan2(z.imag, z.real)."
assert (lambda p, r, v: (isinstance(p, (tuple, list)) or getattr(p, 'shape', None) == (2,)) and len(p) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) for x in p) and abs(p[0] - r) < 1e-8 and abs(p[1] - v) < 1e-8)(polar(-1-2j), 5**0.5, -2.0344439357957027), "polar(-1-2j) skal gi lengden √5 ≈ 2.236 og vinkelen ≈ -2.034. Pilen peker ned mot venstre, så vinkelen ligger mellom -π og -π/2."
assert (lambda p, r, v: (isinstance(p, (tuple, list)) or getattr(p, 'shape', None) == (2,)) and len(p) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) for x in p) and abs(p[0] - r) < 1e-8 and abs(p[1] - v) < 1e-8)(polar(-4+3j), 5, 2.498091544796509), "polar(-4+3j) skal gi lengden 5 og vinkelen ≈ 2.498. Pilen peker opp mot venstre, så vinkelen ligger mellom π/2 og π."
assert all((lambda p, r, v: (isinstance(p, (tuple, list)) or getattr(p, 'shape', None) == (2,)) and len(p) == 2 and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) for x in p) and abs(p[0] - r) < 1e-8 and abs(p[1] - v) < 1e-8)(polar(z), r, v) for z, r, v in ((3-2j, 13**0.5, -0.5880026035475675), (1+1j, 2**0.5, __import__('math').pi/4), (5, 5, 0), (2j, 2, __import__('math').pi/2))), "polar(3-2j) skal gi lengden √13 ≈ 3.606 og vinkelen ≈ -0.588, som i fane 3.1. polar(1+1j) skal gi (√2, π/4), polar(5) skal gi (5, 0), og polar(2j) skal gi (2, π/2)."

## RIGHT ##
import math

def polar(z):
    r = abs(z)
    v = math.atan2(z.imag, z.real)
    return (r, v)

## WRONG ##
import math

def polar(z):
    r = abs(z)
    v = math.atan2(z.real, z.imag)
    return (r, v)
```
#### 2. Komplekse koeffisienter

Fullfør `koeffisienter(a, b)`, som gjør om cosinus- og sinuskoeffisientene $a_n$ og $b_n$ til de komplekse koeffisientene $c_n$ fra fane 3.2. For $n>0$ er $c_n=(a_n-jb_n)/2$. Listene `a` og `b` er like lange, og `a[k]` og `b[k]` hører til samme $n$. Returner en liste med like mange komplekse tall. Tallet på plass `k` i listen skal være `a[k]` minus $j$ ganger `b[k]`, delt på 2. Skriv $j$ som `1j` i Python. Lag en tom liste, gå gjennom `k` i `range(len(a))` og bruk `append`. For eksempel har $\cos(t)+2\sin(2t)$ koeffisientene $a_1=1$, $b_1=0$, $a_2=0$ og $b_2=2$. Da skal `koeffisienter([1, 0], [0, 2])` gi `[0.5, -1j]`, altså $c_1=1/2$ og $c_2=-j$. Python viser 0,5 som `(0.5+0j)` når tallet er komplekst.

```{.py-exercise}
#| label: fourier-spectrum-complex-coefficients
#| caption: Komplekse koeffisienter
#| task: "Fullfør koeffisienter(a, b), som gjør om cosinus- og sinuskoeffisientene a_n og b_n til de komplekse koeffisientene c_n fra fane 3.2. For n > 0 er c_n = (a_n - j·b_n)/2. Listene a og b er like lange, og a[k] og b[k] hører til samme n. Returner en liste med like mange komplekse tall. Tallet på plass k i listen skal være a[k] minus j ganger b[k], delt på 2. Skriv j som 1j i Python. Lag en tom liste, gå gjennom k i range(len(a)) og bruk append. For eksempel har cos(t) + 2sin(2t) koeffisientene a_1 = 1, b_1 = 0, a_2 = 0 og b_2 = 2. Da skal koeffisienter([1, 0], [0, 2]) gi [0.5, -1j], altså c_1 = 1/2 og c_2 = -j. Python viser 0,5 som (0.5+0j) når tallet er komplekst."
def koeffisienter(a, b):
    # Lag en tom liste.
    # Gå gjennom k = 0, 1, ..., len(a) - 1 og legg til koeffisienten for nummer k.
    # Returner listen.
    pass

## TESTS ##
assert (lambda c, svar: (isinstance(c, (list, tuple)) or getattr(c, 'ndim', 0) == 1) and len(c) == len(svar) and all(isinstance(x, __import__('numbers').Number) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(c, svar)))(koeffisienter([1, 0], [0, 2]), [0.5, -1j]), "koeffisienter([1, 0], [0, 2]) skal gi [0.5, -1j]. Regn ut (a[k] - j·b[k])/2 med minus foran b[k], og skriv j som 1j."
assert all((lambda c, n: (isinstance(c, (list, tuple)) or getattr(c, 'ndim', 0) == 1) and len(c) == n)(koeffisienter(a, b), len(a)) for a, b in (([1, 2, 3, 4, 5], [0, 1, 0, 1, 0]), ([7], [7]))), "Svaret skal være en liste med ett tall for hver k. koeffisienter([7], [7]) skal gi én verdi, og fem tall i a og b skal gi fem verdier."
assert (lambda c, svar: (isinstance(c, (list, tuple)) or getattr(c, 'ndim', 0) == 1) and len(c) == len(svar) and all(isinstance(x, __import__('numbers').Number) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(c, svar)))(koeffisienter([4, -2, 0], [2, 1, -6]), [2-1j, -1-0.5j, 3j]), "koeffisienter([4, -2, 0], [2, 1, -6]) skal gi [2-1j, -1-0.5j, 3j]."
assert (lambda c, svar: (isinstance(c, (list, tuple)) or getattr(c, 'ndim', 0) == 1) and len(c) == len(svar) and all(isinstance(x, __import__('numbers').Number) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(c, svar)))(koeffisienter([0.5], [-0.5]), [0.25+0.25j]), "koeffisienter([0.5], [-0.5]) skal gi [0.25+0.25j]. En negativ b gir positiv imaginærdel i c."
assert all((lambda c, svar: (isinstance(c, (list, tuple)) or getattr(c, 'ndim', 0) == 1) and len(c) == len(svar) and all(isinstance(x, __import__('numbers').Number) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(c, svar)))(koeffisienter(a, b), svar) for a, b, svar in (([2, 4, 6], [0, 0, 0], [1, 2, 3]), ([0, -1], [0, 0], [0, -0.5]))), "Når alle b er null, er c = a/2. koeffisienter([2, 4, 6], [0, 0, 0]) skal gi [1, 2, 3]."

## RIGHT ##
def koeffisienter(a, b):
    c = []
    for k in range(len(a)):
        c.append((a[k] - 1j*b[k])/2)
    return c

## WRONG ##
def koeffisienter(a, b):
    c = []
    for k in range(len(a)):
        c.append((a[k] + 1j*b[k])/2)
    return c
```
#### 3. Punkter på pulsspekteret

Fullfør `pulspunkter(L, N)`, som regner ut punktene på pulsspekteret fra fane 3.3. Der gjentar vi pulsen med høyde 1 fra $-1$ til 1 med periode $L$. Frekvensene i rekken ligger $\Delta\omega=2\pi/L$ fra hverandre, og de skalerte koeffisientene $Lc_n$ ligger på kurven $F(\omega)=2\sin(\omega)/\omega$, med $F(0)=2$. Returner en NumPy-array med de $N+1$ tallene $Lc_n=F(n\Delta\omega)$ for $n=0,1,\dots,N$. Her er $L>2$, og $N\ge0$ er et heltall. Lag `n` med `np.arange(N+1)` og regn ut alle frekvensene $n\Delta\omega$ på én gang. Bruk så at $F(\omega)$ er `2*np.sinc(omega/np.pi)`, der `omega` er arrayen med frekvenser. `np.sinc(x)` er $\sin(\pi x)/(\pi x)$ med verdi 1 i null, så du slipper å dele på null. For eksempel er $\Delta\omega=\pi/2$ når $L=4$. Da skal `pulspunkter(4, 2)` gi de tre tallene $F(0)=2$, $F(\pi/2)=4/\pi\approx1{,}273$ og $F(\pi)=0$.

```{.py-exercise}
#| label: fourier-spectrum-pulse-spectrum-points
#| caption: Punkter på pulsspekteret
#| task: "Fullfør pulspunkter(L, N), som regner ut punktene på pulsspekteret fra fane 3.3. Der gjentar vi pulsen med høyde 1 fra -1 til 1 med periode L. Frekvensene i rekken ligger Δω = 2π/L fra hverandre, og de skalerte koeffisientene L·c_n ligger på kurven F(ω) = 2sin(ω)/ω, med F(0) = 2. Returner en NumPy-array med de N+1 tallene L·c_n = F(n·Δω) for n = 0, 1, ..., N. Her er L > 2, og N ≥ 0 er et heltall. Lag n med np.arange(N+1) og regn ut alle frekvensene n·Δω på én gang. Bruk så at F(ω) er 2*np.sinc(omega/np.pi), der omega er arrayen med frekvenser. np.sinc(x) er sin(πx)/(πx) med verdi 1 i null, så du slipper å dele på null. For eksempel er Δω = π/2 når L = 4. Da skal pulspunkter(4, 2) gi de tre tallene F(0) = 2, F(π/2) = 4/π ≈ 1,273 og F(π) = 0."
import numpy as np

def pulspunkter(L, N):
    # Lag en array med n = 0, 1, ..., N.
    # Regn ut frekvensene n·Δω for alle n på én gang.
    # Returner F i disse frekvensene.
    pass

## TESTS ##
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(pulspunkter(4, 2), [2, 4/__import__('math').pi, 0]), "pulspunkter(4, 2) skal gi [2, 4/π, 0] ≈ [2, 1.273, 0]. Med L = 4 er Δω = 2π/4 = π/2, og F(0) = 2 er arealet under pulsen. np.sinc ganger selv med π, så frekvensen må deles på π inne i np.sinc."
assert all((lambda v, n: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == n)(pulspunkter(L, N), N + 1) for L, N in ((8, 5), (3, 0), (20, 40))), "Svaret skal ha N+1 tall, ett for hver n = 0, 1, ..., N. pulspunkter(8, 5) skal gi seks tall, og pulspunkter(3, 0) skal gi ett tall."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(pulspunkter(8, 4), [2, 1.8006326323142121, 1.2732395447351628, 0.6002108774380708, 0]), "pulspunkter(8, 4) skal gi omtrent [2, 1.801, 1.273, 0.600, 0]. Her er Δω = 2π/8 = π/4."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(pulspunkter(3, 3), [2, 0.8269933431326882, -0.41349667156634395, 0]), "pulspunkter(3, 3) skal gi omtrent [2, 0.827, -0.413, 0]. Her er Δω = 2π/3, og F(4π/3) er negativ."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(pulspunkter(20, 40), [2] + [20*__import__('math').sin(n*__import__('math').pi/10)/(n*__import__('math').pi) for n in range(1, 41)]), "pulspunkter(20, 40) skal gi F(n·π/10) for n = 0, 1, ..., 40. For eksempel er tall nummer 5 lik F(π/2) = 4/π ≈ 1.273, og det siste er F(4π) = 0."

## RIGHT ##
import numpy as np

def pulspunkter(L, N):
    n = np.arange(N+1)
    omega = 2*np.pi*n/L
    return 2*np.sinc(omega/np.pi)

## WRONG ##
import numpy as np

def pulspunkter(L, N):
    n = np.arange(N+1)
    omega = 2*np.pi*n/L
    return 2*np.sinc(omega)
```
#### 4. Positive og negative frekvenser

Funksjonen `delsum(t, N)` skal regne ut en delsum av den komplekse fourierrekken fra fane 3.2. Den rekken er en sum over både positive og negative $n$. Vi ser på $f(t)=t$ på $(-1/2,1/2)$ med periode $L=1$. Da er $c_0=0$ og $c_n=j(-1)^n/(2\pi n)$ for $n\ne0$, og delsummen er

$$
S_N(t)=\sum_{n=-N}^{N} c_n e^{j2\pi nt}.
$$

Leddene for $n$ og $-n$ er komplekskonjugerte, så summen er reell. Når $N$ vokser, nærmer $S_N(t)$ seg $t$. Startkoden går bare gjennom $n=1,\dots,N$ og mangler leddene for negative $n$. Endre løkken slik at den går gjennom $n=-N,\dots,N$. Husk at `range` stopper før sluttverdien. Hopp over $n=0$ med en `if`-test, siden $c_0=0$ og formelen for $c_n$ deler på null der. Behold `.real`, slik at svaret blir et reelt tall. For eksempel skal `delsum(0.25, 1)` gi $1/\pi\approx0{,}318$, men startkoden gir $1/(2\pi)\approx0{,}159$.

```{.py-exercise}
#| label: fourier-spectrum-complex-partial-sum
#| caption: Positive og negative frekvenser
#| task: "Funksjonen delsum(t, N) skal regne ut en delsum av den komplekse fourierrekken fra fane 3.2. Den rekken er en sum over både positive og negative n. Vi ser på f(t) = t på (-1/2, 1/2) med periode L = 1. Da er c_0 = 0 og c_n = j(-1)^n/(2πn) for n ≠ 0, og delsummen er S_N(t) = summen av c_n·e^(j2πnt) for n = -N, ..., N. Leddene for n og -n er komplekskonjugerte, så summen er reell. Når N vokser, nærmer S_N(t) seg t. Startkoden går bare gjennom n = 1, ..., N og mangler leddene for negative n. Endre løkken slik at den går gjennom n = -N, ..., N. Husk at range stopper før sluttverdien. Hopp over n = 0 med en if-test, siden c_0 = 0 og formelen for c_n deler på null der. Behold .real, slik at svaret blir et reelt tall. For eksempel skal delsum(0.25, 1) gi 1/π ≈ 0,318, men startkoden gir 1/(2π) ≈ 0,159."
import numpy as np

def delsum(t, N):
    s = 0
    for n in range(1, N+1):
        c = 1j*(-1)**n/(2*np.pi*n)
        s = s + c*np.exp(1j*2*np.pi*n*t)
    return s.real

## TESTS ##
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(delsum(0.25, 1), 1/__import__('math').pi), "Rekken går over både positive og negative n. delsum(0.25, 1) skal gi 1/π ≈ 0.3183, fordi leddene for n = 1 og n = -1 gir 1/(2π) hver."
assert all((lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(delsum(t, N), 0) for t, N in ((0, 3), (0.5, 2), (-0.5, 5))), "delsum(0, 3), delsum(0.5, 2) og delsum(-0.5, 5) skal gi 0. Der opphever leddene for n og -n hverandre."
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(delsum(0.1, 2), 0.0357325110295964), "delsum(0.1, 2) skal gi omtrent 0.03573. Har du tatt med både n = 2 og n = -2? range(-N, N) stopper ved N-1."
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(delsum(-0.3, 4), -0.25823099471848504), "delsum(-0.3, 4) skal gi omtrent -0.2582. Summen er odde i t, slik som f(t) = t."
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-3)(delsum(0.25, 1001), 0.25), "Med mange ledd skal summen nærme seg f(t) = t. delsum(0.25, 1001) skal gi omtrent 0.25."

## RIGHT ##
import numpy as np

def delsum(t, N):
    s = 0
    for n in range(-N, N+1):
        if n != 0:
            c = 1j*(-1)**n/(2*np.pi*n)
            s = s + c*np.exp(1j*2*np.pi*n*t)
    return s.real

## WRONG ##
import numpy as np

def delsum(t, N):
    s = 0
    for n in range(-N, N):
        if n != 0:
            c = 1j*(-1)**n/(2*np.pi*n)
            s = s + c*np.exp(1j*2*np.pi*n*t)
    return s.real
```
#### 5. Ta med negativ tid

Funksjonen `transform(a, w)` skal regne ut fouriertransformen $F(\omega)=\int_{-\infty}^{\infty}f(t)e^{-j\omega t}\,dt$ fra fane 3.3 med en sum. Signalet er det jevne signalet $f(t)=e^{-a|t|}$, der $a>0$, og `w` er vinkelfrekvensen $\omega$. Tabellen i fane 3.5 gir svaret $F(\omega)=2a/(a^2+\omega^2)$, så vi kan kontrollere summen. Programmet deler tidsaksen i små intervaller med bredde `dt`. I midtpunktet `t` av hvert intervall regner det ut $f(t)e^{-j\omega t}\,dt$, og `np.sum` legger sammen bidragene. Vi stopper ved $|t|=40$, der signalet nesten er null. Startkoden tar bare med $t>0$ og bruker $e^{-at}$. Den regner derfor ut transformen $1/(a+j\omega)$ av $u(t)e^{-at}$ i stedet. Endre linjene for `t` og `f` slik at summen også tar med negativ tid. Der er signalet $e^{at}$, så bruk `abs(t)`. Returner $F(\omega)$ som et tall. Det blir reelt, bortsett fra små avrundingsfeil, fordi signalet er jevnt. For eksempel skal `transform(1, 1)` gi $2/(1+1)=1$, men startkoden gir $1/(1+j)=0{,}5-0{,}5j$. Ved $\omega=0$ skal vi få arealet under signalet, så `transform(1, 0)` skal gi 2 og ikke 1.

```{.py-exercise}
#| label: fourier-spectrum-two-sided-transform
#| caption: Ta med negativ tid
#| task: "Funksjonen transform(a, w) skal regne ut fouriertransformen F(ω) = integralet av f(t)·e^(-jωt) dt over hele tidsaksen, fra fane 3.3, med en sum. Signalet er det jevne signalet f(t) = e^(-a|t|), der a > 0, og w er vinkelfrekvensen ω. Tabellen i fane 3.5 gir svaret F(ω) = 2a/(a² + ω²), så vi kan kontrollere summen. Programmet deler tidsaksen i små intervaller med bredde dt. I midtpunktet t av hvert intervall regner det ut f(t)·e^(-jωt)·dt, og np.sum legger sammen bidragene. Vi stopper ved |t| = 40, der signalet nesten er null. Startkoden tar bare med t > 0 og bruker e^(-at). Den regner derfor ut transformen 1/(a + jω) av u(t)e^(-at) i stedet. Endre linjene for t og f slik at summen også tar med negativ tid. Der er signalet e^(at), så bruk abs(t). Returner F(ω) som et tall. Det blir reelt, bortsett fra små avrundingsfeil, fordi signalet er jevnt. For eksempel skal transform(1, 1) gi 2/(1+1) = 1, men startkoden gir 1/(1+j) = 0,5 - 0,5j. Ved ω = 0 skal vi få arealet under signalet, så transform(1, 0) skal gi 2 og ikke 1."
import numpy as np

def transform(a, w):
    dt = 0.001
    # Midtpunktene i intervaller med bredde dt fra 0 til 40.
    t = np.arange(0, 40, dt) + dt/2
    f = np.exp(-a*t)
    F = np.sum(f*np.exp(-1j*w*t))*dt
    return F

## TESTS ##
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-3)(transform(1, 1), 1), "Signalet e^(-a|t|) finnes også for t < 0. transform(1, 1) skal gi 2·1/(1+1) = 1. Startkoden gir 1/(1+j) = 0.5-0.5j, som er transformen av u(t)e^(-t)."
assert all((lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-3)(transform(a, 0), svar) for a, svar in ((1, 2), (2, 1))), "Ved ω = 0 er transformen arealet under hele signalet. transform(1, 0) skal gi 2, og transform(2, 0) skal gi 1."
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-3)(transform(2, 1), 0.8), "transform(2, 1) skal gi 2·2/(4+1) = 0.8."
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-3)(transform(1, -3), 0.2), "transform(1, -3) skal gi 2/(1+9) = 0.2. Et jevnt signal gir samme verdi for ω og -ω, og ingen imaginærdel."
assert (lambda v, svar: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - svar) < 1e-3)(transform(0.5, 2), 0.23529411764705882), "transform(0.5, 2) skal gi 2·0.5/(0.25+4) ≈ 0.2353."

## RIGHT ##
import numpy as np

def transform(a, w):
    dt = 0.001
    t = np.arange(-40, 40, dt) + dt/2
    f = np.exp(-a*abs(t))
    F = np.sum(f*np.exp(-1j*w*t))*dt
    return F

## WRONG ##
import numpy as np

def transform(a, w):
    dt = 0.001
    t = np.arange(0, 40, dt) + dt/2
    f = np.exp(-a*t)
    F = np.sum(f*np.exp(-1j*w*t))*dt
    return 2*F
```
### 6. Feilsøking – En puls som blir for høy {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne igjen pulsen fra fane 3.3 med den inverse transformen av $2\sin(\omega)/\omega$. Pulsen har høyde 1 for $|t|<1$ og 0 for $|t|>1$. I kanten $t=1$ skal vi få middelverdien 0,5. Utskriften har riktig form, men feil høyde. Finn ut hvorfor, og rett programmet. Kjør også med transformen $2/(1+\omega^2)$ fra fane 3.5. Da skal du få $e^{-|t|}$, som er 1 ved $t=0$ og omtrent 0,37 ved $t=1$.

```{.pyodide-python}
#| label: fourier-spectrum-debug
#| task: "Programmet skal finne igjen pulsen fra fane 3.3 med den inverse transformen av 2sin(ω)/ω. Pulsen har høyde 1 for |t| < 1 og 0 for |t| > 1. I kanten t = 1 skal vi få middelverdien 0,5. Utskriften har riktig form, men feil høyde. Finn ut hvorfor, og rett programmet. Kjør også med transformen 2/(1+ω²) fra fane 3.5. Da skal du få e^(-|t|), som er 1 ved t = 0 og omtrent 0,37 ved t = 1. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

grense = 2500
omega = np.linspace(-grense, grense, 500001)
spekter = 2*np.sinc(omega/np.pi)
for tidspunkt in [0, 0.5, 1, 2]:
    # Integralet er bredden ganger gjennomsnittet.
    hoyde = 2*grense*np.mean(spekter*np.exp(1j*omega*tidspunkt))
    print("Tid", tidspunkt, "  Verdi", round(hoyde.real, 2))
```
