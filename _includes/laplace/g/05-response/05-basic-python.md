I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Verdien av overføringsfunksjonen

Vi trenger verdien av overføringsfunksjonen $H(s)=1/(s^2+3s+2)$ fra fane 5.1, både for reelle $s\geq 0$ og for komplekse $s$ som $2j$ i fane 5.4. Fullfør `system(s)` slik at den returnerer tallet $H(s)$. Skriv nevneren med `**`, `*` og `+`, og sett hele nevneren i parentes. Da virker koden også for komplekse tall, og du trenger ingen import. For eksempel skal `system(1)` gi $1/6\approx 0{,}1667$, og `system(2j)` skal gi $(-1-3j)/20=-0{,}05-0{,}15j$ som i fane 5.4.

```{.py-exercise}
#| label: laplace-response-transfer-value
#| caption: Verdien av overføringsfunksjonen
#| task: "Vi trenger verdien av overføringsfunksjonen H(s) = 1/(s^2+3s+2) fra fane 5.1, både for reelle s ≥ 0 og for komplekse s som 2j i fane 5.4. Fullfør system(s) slik at den returnerer tallet H(s). Skriv nevneren med **, * og +, og sett hele nevneren i parentes. Da virker koden også for komplekse tall, og du trenger ingen import. For eksempel skal system(1) gi 1/6 ≈ 0,1667, og system(2j) skal gi (-1-3j)/20 = -0,05-0,15j som i fane 5.4."
def system(s):
    # Regn ut nevneren til H(s).
    # Returner 1 delt på nevneren.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 1/6) < 1e-8)(system(1)), "`system(1)` skal gi 1/6 ≈ 0,1667. Hele nevneren s² + 3s + 2 må stå i parentes."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - e) < 1e-8)(system(s)) for s, e in ((0, 0.5), (0.5, 1/3.75))), "`system(0)` skal gi 0,5 og `system(0.5)` skal gi 0,2667."
assert (lambda v: isinstance(v, __import__('numbers').Complex) and not isinstance(v, bool) and abs(v - (-0.05-0.15j)) < 1e-8)(system(2j)), "`system(2j)` skal gi -0,05-0,15j som i fane 5.4. Bruk bare +, * og ** i formelen, ikke abs eller math, så virker den også for komplekse s."
assert (lambda v: isinstance(v, __import__('numbers').Complex) and not isinstance(v, bool) and abs(v - (0.1-0.3j)) < 1e-8)(system(1j)), "`system(1j)` skal gi 0,1-0,3j, fordi (1j)**2 = -1 og H(j) = 1/(1+3j)."

## RIGHT ##
def system(s):
    nevner = s**2 + 3*s + 2
    return 1 / nevner

## WRONG ##
def system(s):
    return 1 / (s+1) * (s+2)
```
#### 2. Forsterkning for mange frekvenser

Funksjonen `forsterkning(w)` skal gi forsterkningen $K=|H(j\omega)|$ fra fane 5.4 for mange vinkelfrekvenser på én gang. $K$ sier hvor mye systemet $H(s)=1/(s^2+3s+2)$ forsterker en sinus med vinkelfrekvens $\omega$. Her er `w` en NumPy-array med vinkelfrekvenser $\omega\geq 0$ i rad/s. Returner en NumPy-array med $K$ for hver verdi i `w`. Sett `s = 1j*w` og regn ut $H(s)$ for hele arrayen på én gang. Bruk så `np.abs` for å få lengden av hvert komplekst tall. Funksjonen fra oppgave 1 finnes ikke her, så skriv formelen for $H$ på nytt. For eksempel skal `forsterkning(np.array([0, 2]))` gi omtrent `[0.5, 0.158]`, fordi $H(0)=1/2$ og $|H(2j)|=1/(2\sqrt{10})$ som i fane 5.4.

```{.py-exercise}
#| label: laplace-response-gain-curve
#| caption: Forsterkning for mange frekvenser
#| task: "Funksjonen forsterkning(w) skal gi forsterkningen K = |H(jω)| fra fane 5.4 for mange vinkelfrekvenser på én gang. K sier hvor mye systemet H(s) = 1/(s^2+3s+2) forsterker en sinus med vinkelfrekvens ω. Her er w en NumPy-array med vinkelfrekvenser ω ≥ 0 i rad/s. Returner en NumPy-array med K for hver verdi i w. Sett s = 1j*w og regn ut H(s) for hele arrayen på én gang. Bruk så np.abs for å få lengden av hvert komplekst tall. Funksjonen fra oppgave 1 finnes ikke her, så skriv formelen for H på nytt. For eksempel skal forsterkning(np.array([0, 2])) gi omtrent [0.5, 0.158], fordi H(0) = 1/2 og |H(2j)| = 1/(2·sqrt(10)) som i fane 5.4."
import numpy as np

def forsterkning(w):
    # Lag s = jω for alle verdiene i w.
    # Regn ut H(s) for hele arrayen.
    # Returner lengden av hvert komplekst tall.
    pass

## TESTS ##
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 2 and np.isrealobj(v) and np.allclose(v, [0.5, 0.15811388300841897], rtol=0, atol=1e-6))(forsterkning(np.array([0, 2]))))(__import__('numpy')), "`forsterkning(np.array([0, 2]))` skal gi omtrent 0,5 og 0,158. Sett s = 1j*w, slik at s² = -ω², og ta lengden med np.abs."
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 1 and np.isrealobj(v) and np.allclose(v, [0.31622776601683794], rtol=0, atol=1e-6))(forsterkning(np.array([1.0]))))(__import__('numpy')), "`forsterkning(np.array([1.0]))` skal gi én verdi, omtrent 0,316, fordi H(j) = 1/(1+3j)."
assert (lambda np: (lambda x: (lambda v: np.ndim(v) == 1 and len(v) == 5 and np.isrealobj(v) and np.allclose(v, 1/np.sqrt((2 - x**2)**2 + 9*x**2), rtol=0, atol=1e-6))(forsterkning(x)))(np.linspace(0, 10, 5)))(__import__('numpy')), "`forsterkning(np.linspace(0, 10, 5))` skal gi 5 reelle tall, omtrent 0,5, 0,116, 0,0364, 0,0170 og 0,00976. Forsterkningen blir mindre når ω øker."
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 2 and np.isrealobj(v) and np.allclose(v, [0.43386092, 0.0877058], rtol=0, atol=1e-6))(forsterkning(np.array([0.5, 3.0]))))(__import__('numpy')), "`forsterkning(np.array([0.5, 3.0]))` skal gi omtrent 0,434 og 0,0877."

## RIGHT ##
import numpy as np

def forsterkning(w):
    s = 1j*w
    H = 1 / (s**2 + 3*s + 2)
    return np.abs(H)

## WRONG ##
import numpy as np

def forsterkning(w):
    s = w
    H = 1 / (s**2 + 3*s + 2)
    return np.abs(H)
```
#### 3. Den varige svingningen

Funksjonen `stasjonaer(A, w, t)` skal finne den varige svingningen med snarveien i fane 5.4, uten delbrøker. Systemet er $H(s)=1/(s^2+3s+2)$, og pådraget er $f(t)=A\sin(\omega t)$. Da er

$$
y_{\mathrm{ss}}(t)=AK\sin(\omega t+\varphi),
$$

der $K=|H(j\omega)|$ og $\varphi$ er vinkelen til det komplekse tallet $H(j\omega)$ i radianer. Her er `A` og `w` positive tall, med `w` i rad/s, og `t` er en NumPy-array med tider i sekunder. Returner en NumPy-array med $y_{\mathrm{ss}}$ for hver tid i `t`. Regn ut $H$ ved `s = 1j*w`. Bruk `np.abs` for $K$, `np.angle` for $\varphi$ og `np.sin` for sinus. `np.angle(H)` gir samme vinkel som `math.atan2(H.imag, H.real)` i fane 5.4, og den er i radianer slik `np.sin` trenger. For eksempel er $y_{\mathrm{ss}}(t)=-3\cos(2t)-\sin(2t)$ i fane 5.3 når $A=20$ og $\omega=2$. Derfor skal `stasjonaer(20, 2, np.array([0.0]))` gi `[-3.0]`.

```{.py-exercise}
#| label: laplace-response-steady-oscillation
#| caption: Den varige svingningen
#| task: "Funksjonen stasjonaer(A, w, t) skal finne den varige svingningen med snarveien i fane 5.4, uten delbrøker. Systemet er H(s) = 1/(s^2+3s+2), og pådraget er f(t) = A sin(ωt). Da er y_ss(t) = A K sin(ωt + φ), der K = |H(jω)| og φ er vinkelen til det komplekse tallet H(jω) i radianer. Her er A og w positive tall, med w i rad/s, og t er en NumPy-array med tider i sekunder. Returner en NumPy-array med y_ss for hver tid i t. Regn ut H ved s = 1j*w. Bruk np.abs for K, np.angle for φ og np.sin for sinus. np.angle(H) gir samme vinkel som math.atan2(H.imag, H.real) i fane 5.4, og den er i radianer slik np.sin trenger. For eksempel er y_ss(t) = -3cos(2t) - sin(2t) i fane 5.3 når A = 20 og ω = 2. Derfor skal stasjonaer(20, 2, np.array([0.0])) gi [-3.0]."
import numpy as np

def stasjonaer(A, w, t):
    # Regn ut H(jω) for denne vinkelfrekvensen.
    # Finn forsterkningen K og fasen φ i radianer.
    # Returner den varige svingningen for alle tidene i t.
    pass

## TESTS ##
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 1 and np.isrealobj(v) and np.allclose(v, [-3.0], rtol=0, atol=1e-6))(stasjonaer(20, 2, np.array([0.0]))))(__import__('numpy')), "`stasjonaer(20, 2, np.array([0.0]))` skal gi -3,0, som -3cos(0) - sin(0) i fane 5.3. Husk fasen φ inne i sinus, målt i radianer."
assert (lambda np: (lambda t: (lambda v: np.ndim(v) == 1 and len(v) == 7 and np.isrealobj(v) and np.allclose(v, -3*np.cos(2*t) - np.sin(2*t), rtol=0, atol=1e-6))(stasjonaer(20, 2, t)))(np.linspace(0, 3, 7)))(__import__('numpy')), "`stasjonaer(20, 2, np.linspace(0, 3, 7))` skal gi -3cos(2t) - sin(2t) fra fane 5.3, med én reell verdi for hver av de 7 tidene."
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 3 and np.isrealobj(v) and np.allclose(v, [-0.3, -0.07794359, 0.21577379], rtol=0, atol=1e-6))(stasjonaer(1, 1, np.array([0.0, 1.0, 2.0]))))(__import__('numpy')), "`stasjonaer(1, 1, np.array([0.0, 1.0, 2.0]))` skal gi omtrent -0,300, -0,078 og 0,216. Her er H(j) = (1-3j)/10."
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 2 and np.isrealobj(v) and np.allclose(v, [-0.17647059, -0.11377062], rtol=0, atol=1e-6))(stasjonaer(5, 4, np.array([0.0, 0.5]))))(__import__('numpy')), "`stasjonaer(5, 4, np.array([0.0, 0.5]))` skal gi omtrent -0,176 og -0,114."

## RIGHT ##
import numpy as np

def stasjonaer(A, w, t):
    s = 1j*w
    H = 1 / (s**2 + 3*s + 2)
    K = np.abs(H)
    fi = np.angle(H)
    return A*K*np.sin(w*t + fi)

## WRONG ##
import numpy as np

def stasjonaer(A, w, t):
    s = 1j*w
    H = 1 / (s**2 + 3*s + 2)
    K = np.abs(H)
    fi = np.degrees(np.angle(H))
    return A*K*np.sin(w*t + fi)
```
#### 4. Respons som konvolusjon

Programmet `pulsrespons(t)` skal finne responsen på trekantpulsen fra fane 4.1 ved å regne ut konvolusjonen fra fane 5.1 som en sum. Pulsen $f$ går gjennom $(0,0)$, $(1,3)$ og $(4,0)$, og $h(t)=e^{-t}-e^{-2t}$ er impulsresponsen fra fane 5.2. Ved tiden $t\geq 0$ (i sekunder) er responsen tallet

$$
y(t)=\int_0^t h(t-v)f(v)\,dv.
$$

Pådraget ved tiden $v$ får altså vekten $h(t-v)$.

Programmet lager 2001 tider `v` fra 0 til `t` og finner $f$ med `np.interp` som i fane 5.3. `np.sum` legger sammen alle produktene, og summen ganges med steget `dv`. Svaret skal stemme med kurven i fane 4.1, der toppen er omtrent $0{,}902$ ved $t=2{,}63$ s. For eksempel skal `pulsrespons(1)` gi omtrent $0{,}252$, som er $3g(1)$ med rampesvaret $g$ fra fane 4.1. Nå gir koden omtrent $0{,}347$. Etter $t=4$ blir svaret dessuten stående på $0{,}932$, selv om responsen skal dø ut når pulsen er over. Sammenlign linjen som lager `h` med formelen for $y(t)$, og rett den.

```{.py-exercise}
#| label: laplace-response-pulse-convolution
#| caption: Respons som konvolusjon
#| task: "Programmet pulsrespons(t) skal finne responsen på trekantpulsen fra fane 4.1 ved å regne ut konvolusjonen fra fane 5.1 som en sum. Pulsen f går gjennom (0,0), (1,3) og (4,0), og h(t) = e^(-t) - e^(-2t) er impulsresponsen fra fane 5.2. Ved tiden t ≥ 0 (i sekunder) er responsen tallet y(t) = integralet fra 0 til t av h(t-v) f(v) dv. Pådraget ved tiden v får altså vekten h(t-v). Programmet lager 2001 tider v fra 0 til t og finner f med np.interp som i fane 5.3. np.sum legger sammen alle produktene, og summen ganges med steget dv. Svaret skal stemme med kurven i fane 4.1, der toppen er omtrent 0,902 ved t = 2,63 s. For eksempel skal pulsrespons(1) gi omtrent 0,252, som er 3g(1) med rampesvaret g fra fane 4.1. Nå gir koden omtrent 0,347. Etter t = 4 blir svaret dessuten stående på 0,932, selv om responsen skal dø ut når pulsen er over. Sammenlign linjen som lager h med formelen for y(t), og rett den."
import numpy as np

def pulsrespons(t):
    v = np.linspace(0, t, 2001)              # tider fra 0 til t
    dv = v[1] - v[0]                         # steget mellom tidene
    f = np.interp(v, [0, 1, 4], [0, 3, 0])   # trekantpulsen ved hver v
    h = np.exp(-v) - np.exp(-2*v)            # vekten til pådraget ved v
    return np.sum(h*f) * dv

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.2521368610868675) < 1e-3)(pulsrespons(1)), "`pulsrespons(1)` skal gi omtrent 0,252, som er 3g(1) fra fane 4.1. Pådraget ved tiden v skal ha vekten h(t - v). Se hvilken vekt koden bruker nå."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - e) < 1e-3)(pulsrespons(t)) for t, e in ((2, 0.8060866390941309), (2.63, 0.902009009687184))), "`pulsrespons(2)` skal gi omtrent 0,806 og `pulsrespons(2.63)` omtrent 0,902, toppen av kurven i fane 4.1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.2812983184851897) < 1e-3)(pulsrespons(5)), "`pulsrespons(5)` skal gi omtrent 0,281. Pulsen er over ved t = 4, og etter det skal responsen avta."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.015591380380586939) < 1e-3)(pulsrespons(8)), "`pulsrespons(8)` skal gi omtrent 0,016. Responsen skal dø ut når pulsen er over."

## RIGHT ##
import numpy as np

def pulsrespons(t):
    v = np.linspace(0, t, 2001)              # tider fra 0 til t
    dv = v[1] - v[0]                         # steget mellom tidene
    f = np.interp(v, [0, 1, 4], [0, 3, 0])   # trekantpulsen ved hver v
    h = np.exp(-(t-v)) - np.exp(-2*(t-v))    # vekten h(t - v)
    return np.sum(h*f) * dv

## WRONG ##
import numpy as np

def pulsrespons(t):
    v = np.linspace(0, t, 2001)
    dv = v[1] - v[0]
    f = np.interp(v, [0, 1, 4], [0, 3, 0])
    h = np.exp(-t) - np.exp(-2*t)
    return np.sum(h*f) * dv
```
#### 5. Flere frekvenser samtidig

Programmet `flere_frekvenser(ledd, t)` skal finne den varige svingningen når pådraget er en sum av sinusledd, som i «Flere frekvenser samtidig» i fane 5.4. Systemet er $H(s)=10/(s^2+4s+4)$ fra samme fane. `ledd` er en liste med par `(A, w)`, ett for hvert ledd $A\sin(\omega t)$ i pådraget, med $A>0$ og $\omega>0$ i rad/s. `t` er en NumPy-array med tider i sekunder. Vi regner for hver frekvens for seg og legger sammen. Hvert ledd gir bidraget $AK\sin(\omega t+\varphi)$, der $K=|H(j\omega)|$ og $\varphi$ er vinkelen til $H(j\omega)$. Funksjonen skal returnere summen av alle bidragene som en NumPy-array med én verdi for hver tid i `t`. I koden lager `np.zeros(len(t))` en array med nuller som er like lang som `t`. Løkken regner ut $H(j\omega)$, $K$, $\varphi$ og bidraget for hvert ledd.

For pådraget $\sin t+4\sin(2t)$ gir $K$ og $\varphi$ fra tabellen i fane 5.4

$$
\begin{aligned}
y_{\mathrm{ss}}(t)&=2\sin(t-53{,}13^\circ)+5\sin(2t-90^\circ)\\
&=1{,}2\sin t-1{,}6\cos t-5\cos(2t).
\end{aligned}
$$

Derfor skal `flere_frekvenser([(1, 1), (4, 2)], np.array([0.0]))` gi `[-6.6]`, men nå gir koden `[-5.0]`. Prøv koden med ett ledd om gangen og sammenlign. Rett programmet slik at alle bidragene kommer med i svaret.

```{.py-exercise}
#| label: laplace-response-several-frequencies
#| caption: Flere frekvenser samtidig
#| task: "Programmet flere_frekvenser(ledd, t) skal finne den varige svingningen når pådraget er en sum av sinusledd, som i «Flere frekvenser samtidig» i fane 5.4. Systemet er H(s) = 10/(s^2+4s+4) fra samme fane. ledd er en liste med par (A, w), ett for hvert ledd A sin(ωt) i pådraget, med A > 0 og ω > 0 i rad/s. t er en NumPy-array med tider i sekunder. Vi regner for hver frekvens for seg og legger sammen. Hvert ledd gir bidraget A K sin(ωt + φ), der K = |H(jω)| og φ er vinkelen til H(jω). Funksjonen skal returnere summen av alle bidragene som en NumPy-array med én verdi for hver tid i t. I koden lager np.zeros(len(t)) en array med nuller som er like lang som t. Løkken regner ut H(jω), K, φ og bidraget for hvert ledd. For pådraget sin(t) + 4sin(2t) gir K og φ fra tabellen i fane 5.4 y_ss(t) = 2sin(t - 53,13°) + 5sin(2t - 90°) = 1,2sin(t) - 1,6cos(t) - 5cos(2t). Derfor skal flere_frekvenser([(1, 1), (4, 2)], np.array([0.0])) gi [-6.6], men nå gir koden [-5.0]. Prøv koden med ett ledd om gangen og sammenlign. Rett programmet slik at alle bidragene kommer med i svaret."
import numpy as np

def flere_frekvenser(ledd, t):
    y = np.zeros(len(t))
    for A, w in ledd:
        s = 1j*w
        H = 10 / (s**2 + 4*s + 4)
        K = np.abs(H)
        fi = np.angle(H)
        y = A*K*np.sin(w*t + fi)
    return y

## TESTS ##
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 1 and np.isrealobj(v) and np.allclose(v, [-6.6], rtol=0, atol=1e-6))(flere_frekvenser([(1, 1), (4, 2)], np.array([0.0]))))(__import__('numpy')), "`flere_frekvenser([(1, 1), (4, 2)], np.array([0.0]))` skal gi -6,6, altså -1,6 fra det første leddet og -5 fra det andre. Begge bidragene skal være med i svaret."
assert (lambda np: (lambda t: (lambda v: np.ndim(v) == 1 and len(v) == 13 and np.isrealobj(v) and np.allclose(v, 1.2*np.sin(t) - 1.6*np.cos(t) - 5*np.cos(2*t), rtol=0, atol=1e-6))(flere_frekvenser([(1, 1), (4, 2)], t)))(np.linspace(0, 6, 13)))(__import__('numpy')), "`flere_frekvenser([(1, 1), (4, 2)], np.linspace(0, 6, 13))` skal gi 1,2sin(t) - 1,6cos(t) - 5cos(2t), med én reell verdi for hver av de 13 tidene."
assert (lambda np: (lambda v: np.ndim(v) == 1 and len(v) == 2 and np.isrealobj(v) and np.allclose(v, [-5.01453287, 1.65803493], rtol=0, atol=1e-6))(flere_frekvenser([(2, 0.5), (1, 1), (3, 4)], np.array([0.0, 1.0]))))(__import__('numpy')), "`flere_frekvenser([(2, 0.5), (1, 1), (3, 4)], np.array([0.0, 1.0]))` skal gi omtrent -5,015 og 1,658, summen av tre bidrag."
assert (lambda np: all((lambda v: np.ndim(v) == 1 and len(v) == 2 and np.isrealobj(v) and np.allclose(v, e, rtol=0, atol=1e-6))(flere_frekvenser(ledd, np.array([0.0, 1.0]))) for ledd, e in (([(1, 1)], [-1.6, 0.14528149]), ([(4, 2)], [-5.0, 2.08073418]))))(__import__('numpy')), "Med bare ett ledd skal du få bidraget A K sin(ωt + φ) fra det leddet. `flere_frekvenser([(1, 1)], np.array([0.0, 1.0]))` skal gi omtrent -1,6 og 0,145."

## RIGHT ##
import numpy as np

def flere_frekvenser(ledd, t):
    y = np.zeros(len(t))
    for A, w in ledd:
        s = 1j*w
        H = 10 / (s**2 + 4*s + 4)
        K = np.abs(H)
        fi = np.angle(H)
        y = y + A*K*np.sin(w*t + fi)
    return y

## WRONG ##
import numpy as np

def flere_frekvenser(ledd, t):
    y = np.zeros(len(t))
    for A, w in ledd:
        s = 1j*w
        H = 10 / (s**2 + 4*s + 4)
        K = np.abs(H)
        fi = np.angle(H)
        y = y + A*K*np.sin(w*t + fi)
        return y
```
### 6. Feilsøking – En fase som alltid er null {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne forsterkningen $K$ og faseforskyvningen når en sinus med vinkelfrekvens $\omega$ går gjennom systemet $H(s)=10/(s^2+4s+4)$ fra fane 5.4. Utskriften skal stemme med tabellen der. For $\omega=1$ skal $K$ bli 2 og fasen $-53{,}1^\circ$. For $\omega=2$ skal $K$ bli 1,25 og fasen $-90^\circ$. Finn ut hvorfor bare raden for $\omega=0$ stemmer, og hvorfor fasen alltid blir null. Kjør også med $\omega=4$. Da skal $K$ bli 0,5 og fasen ligge mellom $-90^\circ$ og $-180^\circ$.

```{.pyodide-python}
#| label: laplace-response-debug
#| task: "Programmet skal finne forsterkningen K og faseforskyvningen når en sinus med vinkelfrekvens ω går gjennom systemet H(s)=10/(s^2+4s+4) fra fane 5.4. Utskriften skal stemme med tabellen der. For ω=1 skal K bli 2 og fasen -53,1 grader. For ω=2 skal K bli 1,25 og fasen -90 grader. Finn ut hvorfor bare raden for ω=0 stemmer, og hvorfor fasen alltid blir null. Kjør også med ω=4. Da skal K bli 0,5 og fasen ligge mellom -90 og -180 grader. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import math

def overforing(s):
    return 10 / (s**2 + 4*s + 4)

for w in [0, 1, 2]:
    s = w
    H = overforing(s)
    K = abs(H)
    fase = math.degrees(math.atan2(H.imag, H.real))
    print(f"ω = {w}: K = {K:.2f}, fase = {fase:.1f} grader")
```
