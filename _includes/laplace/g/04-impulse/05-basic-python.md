I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Vekten til en impuls

Når et signal hopper, får den deriverte en impuls i hoppet, som i fane 4.3. Vekten til impulsen er verdien rett etter hoppet minus verdien rett før, $\Delta=f(t_i^+)-f(t_i^-)$. Fullfør `vekt(forverdi, etterverdi)` slik at den returnerer vekten som et tall. Her er `forverdi` verdien rett før hoppet og `etterverdi` verdien rett etter. Et hopp nedover gir negativ vekt. For eksempel hopper signalet i fane 4.3 fra 8 til 0 ved $t=4$, så `vekt(8, 0)` skal gi $0-8=-8$.

```{.py-exercise}
#| label: laplace-impulse-jump-weight
#| caption: Vekten til en impuls
#| task: "Når et signal hopper, får den deriverte en impuls i hoppet, som i fane 4.3. Vekten til impulsen er verdien rett etter hoppet minus verdien rett før, Delta = f(t_i+) - f(t_i-). Fullfør vekt(forverdi, etterverdi) slik at den returnerer vekten som et tall. Her er forverdi verdien rett før hoppet og etterverdi verdien rett etter. Et hopp nedover gir negativ vekt. For eksempel hopper signalet i fane 4.3 fra 8 til 0 ved t = 4, så vekt(8, 0) skal gi 0 - 8 = -8."
def vekt(forverdi, etterverdi):
    # Regn ut verdien etter hoppet minus verdien før, og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-8)) < 1e-8)(vekt(8, 0)), "Signalet i fane 4.3 hopper fra 8 til 0 ved t = 4. Da skal vekt(8, 0) gi 0 - 8 = -8: verdien etter minus verdien før, så et hopp nedover gir negativ vekt."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(vekt(2, 1.5)), "vekt(2, 1.5) skal gi 1.5 - 2 = -0.5. Behold både fortegn og desimaler."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-6)) < 1e-8)(vekt(5, -1)), "vekt(5, -1) skal gi -1 - 5 = -6."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (b - a)) < 1e-8)(vekt(a, b)) for a, b in ((0, 1), (1, 4), (-2, 1), (0, 0))), "Hopp oppover gir positiv vekt: vekt(0, 1) skal gi 1, vekt(1, 4) skal gi 3 og vekt(-2, 1) skal gi 3. Uten hopp er vekten null, så vekt(0, 0) skal gi 0."

## RIGHT ##
def vekt(forverdi, etterverdi):
    return etterverdi - forverdi

## WRONG ##
def vekt(forverdi, etterverdi):
    return abs(etterverdi - forverdi)
```
#### 2. Vektene i knekkene

En puls som er satt sammen av rette linjestykker, har knekker der stigningstallet endrer seg, som trekanten i fane 4.3. I hver knekk hopper $f'$, og da får $f''$ en impuls. Vekten er det nye stigningstallet minus det gamle, som i oppgave 1. Fullfør `knekkvekter(stigninger)` slik at den returnerer en liste med vektene. Listen `stigninger` har stigningstallene på intervallene i rekkefølge. Det første er 0, fordi pulsen er null før start. Med $n$ stigningstall er det $n-1$ knekker, og vekt nummer `k` er `stigninger[k+1] - stigninger[k]` for $k=0, 1, \dots, n-2$. Bruk en `for`-løkke og `append`. For eksempel har trekanten stigningstallene 0, 3, $-1$ og 0, så `knekkvekter([0, 3, -1, 0])` skal gi `[3, -4, 1]`. Det er vektene i $f''(t)=3\delta(t)-4\delta(t-1)+\delta(t-4)$ fra fane 4.3.

```{.py-exercise}
#| label: laplace-impulse-kink-weights
#| caption: Vektene i knekkene
#| task: "En puls som er satt sammen av rette linjestykker, har knekker der stigningstallet endrer seg, som trekanten i fane 4.3. I hver knekk hopper f', og da får f'' en impuls. Vekten er det nye stigningstallet minus det gamle, som i oppgave 1. Fullfør knekkvekter(stigninger) slik at den returnerer en liste med vektene. Listen stigninger har stigningstallene på intervallene i rekkefølge. Det første er 0, fordi pulsen er null før start. Med n stigningstall er det n - 1 knekker, og vekt nummer k er stigninger[k+1] - stigninger[k] for k = 0, 1, ..., n - 2. Bruk en for-løkke og append. For eksempel har trekanten stigningstallene 0, 3, -1 og 0, så knekkvekter([0, 3, -1, 0]) skal gi [3, -4, 1]. Det er vektene i f''(t) = 3 delta(t) - 4 delta(t - 1) + delta(t - 4) fra fane 4.3."
def knekkvekter(stigninger):
    # Lag en tom liste.
    # Gå gjennom knekkene og legg til nytt minus gammelt stigningstall.
    # Returner listen.
    pass

## TESTS ##
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (3,)) and len(v) == 3 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, (3, -4, 1))))(knekkvekter([0, 3, -1, 0])), "Trekanten i fane 4.3 har stigningstallene 0, 3, -1 og 0. Da skal knekkvekter([0, 3, -1, 0]) gi [3, -4, 1]: nytt minus gammelt stigningstall i hver av de tre knekkene."
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "ndim", 0) == 1) and len(v) == 4)(knekkvekter([0, 2, 0, 1, 0])), "Med n stigningstall er det n - 1 knekker. knekkvekter([0, 2, 0, 1, 0]) skal gi en liste med 4 tall. Returnerer du listen etter løkken?"
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (2,)) and len(v) == 2 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, (2, -2))))(knekkvekter([0, 2, 0])), "En rampe med stigning 2 som flater ut: knekkvekter([0, 2, 0]) skal gi [2, -2]."
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (4,)) and len(v) == 4 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, (0.5, -2, 3.5, -2))))(knekkvekter([0, 0.5, -1.5, 2, 0])), "knekkvekter([0, 0.5, -1.5, 2, 0]) skal gi [0.5, -2.0, 3.5, -2.0]."
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (1,)) and len(v) == 1 and isinstance(v[0], __import__('numbers').Real) and not isinstance(v[0], bool) and abs(v[0] - 1) < 1e-8)(knekkvekter([0, 1])), "Én rampe r(t) har én knekk ved start. knekkvekter([0, 1]) skal gi [1]."

## RIGHT ##
def knekkvekter(stigninger):
    vekter = []
    for k in range(len(stigninger) - 1):
        vekter.append(stigninger[k+1] - stigninger[k])
    return vekter

## WRONG ##
def knekkvekter(stigninger):
    vekter = []
    for k in range(len(stigninger) - 1):
        vekter.append(stigninger[k] - stigninger[k+1])
    return vekter
```
#### 3. Transformen fra knekkene

Funksjonen skal finne transformen av en puls som er satt sammen av rette linjestykker. Som for trekanten i fane 4.3 bruker vi bare knekkene. Hver knekk gir en impuls $w\,\delta(t-d)$ i $f''$, og den har transformen $we^{-sd}$ fra fane 4.2. Fullfør `knekktransform(knekker, s)` slik at den returnerer $F(s)$ som et tall. Listen `knekker` har ett par `(d, w)` for hver knekk, med tiden `d` først og vekten `w` etterpå. Legg sammen $we^{-sd}$ for alle parene. Summen er transformen av $f''$. Pulsen og stigningen er null før start. Da sier regelen for derivasjon at summen er lik $s^2F(s)$, så du må dele summen på $s^2$. Her er $s>0$. Bruk en `for`-løkke over parene, som i kodevinduet i fane 4.3, og `math.exp`. For eksempel er knekkene i trekanten `[(0, 3), (1, -4), (4, 1)]`, og `knekktransform([(0, 3), (1, -4), (4, 1)], 2)` skal gi $(3-4e^{-2}+e^{-8})/4\approx 0{,}615$.

```{.py-exercise}
#| label: laplace-impulse-kink-transform
#| caption: Transformen fra knekkene
#| task: "Funksjonen skal finne transformen av en puls som er satt sammen av rette linjestykker. Som for trekanten i fane 4.3 bruker vi bare knekkene. Hver knekk gir en impuls w delta(t - d) i f'', og den har transformen w e^(-sd) fra fane 4.2. Fullfør knekktransform(knekker, s) slik at den returnerer F(s) som et tall. Listen knekker har ett par (d, w) for hver knekk, med tiden d først og vekten w etterpå. Legg sammen w e^(-sd) for alle parene. Summen er transformen av f''. Pulsen og stigningen er null før start. Da sier regelen for derivasjon at summen er lik s^2 F(s), så du må dele summen på s^2. Her er s > 0. Bruk en for-løkke over parene, som i kodevinduet i fane 4.3, og math.exp. For eksempel er knekkene i trekanten [(0, 3), (1, -4), (4, 1)], og knekktransform([(0, 3), (1, -4), (4, 1)], 2) skal gi (3 - 4e^(-2) + e^(-8))/4, omtrent 0,615."
import math

def knekktransform(knekker, s):
    # Start med summen 0.
    # Gå gjennom parene (d, w) og legg til transformen av hver impuls.
    # Del summen på s i andre og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.6147485824203629)) < 1e-8)(knekktransform([(0, 3), (1, -4), (4, 1)], 2)), "For trekanten skal knekktransform([(0, 3), (1, -4), (4, 1)], 2) gi (3 - 4e^(-2) + e^(-8))/4, omtrent 0.615. Legger du sammen w*e^(-s*d) for alle parene og deler summen på s**2?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0625)) < 1e-8)(knekktransform([(0, 1)], 4)), "Rampen r(t) har én knekk med vekt 1 ved t = 0 og transform 1/s**2. knekktransform([(0, 1)], 4) skal gi 1/16 = 0.0625."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4.414553294057308)) < 1e-8)(knekktransform([(2, 3)], 0.5)), "En rampe med stigning 3 som starter ved t = 2: knekktransform([(2, 3)], 0.5) skal gi 3e^(-1)/0.25, omtrent 4.415. I hvert par kommer tiden d først og vekten w etterpå."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.836850577544316)) < 1e-8)(knekktransform([(0, 3), (1, -4), (4, 1)], 0.5)), "knekktransform([(0, 3), (1, -4), (4, 1)], 0.5) skal gi (3 - 4e^(-0.5) + e^(-2))/0.25, omtrent 2.837."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2111584292515858)) < 1e-8)(knekktransform([(0, 2), (1, -2)], 3)), "En rampe som flater ut ved t = 1: knekktransform([(0, 2), (1, -2)], 3) skal gi (2 - 2e^(-3))/9, omtrent 0.211."

## RIGHT ##
import math

def knekktransform(knekker, s):
    summen = 0
    for d, w in knekker:
        summen = summen + w*math.exp(-s*d)
    return summen / s**2

## WRONG ##
import math

def knekktransform(knekker, s):
    summen = 0
    for d, w in knekker:
        summen = summen + w*math.exp(-s*d)
    return summen
```
#### 4. Spenningsdeling i kretsen

Programmet skal regne ut transformen $V_C(s)$ av kondensatorspenningen i kretsen i fane 4.4, men for vilkårlige komponenter. $R_1$ og $L$ står i serie, og $R_2$ og $C$ står i parallell. Kilden gir 10 V fra $t=0$, så $V(s)=10/s$. Fra fane 4.4 har vi tre regler. I serie legger vi sammen impedansene, så $Z_1=R_1+sL$. For parallellkoblingen legger vi sammen de omvendte impedansene, så $1/Z_p=1/R_2+sC$. Spenningsdeling gir $V_C(s)=\frac{Z_p}{Z_1+Z_p}V(s)$. Alle argumentene er positive tall, med motstand i ohm, induktans i henry og kapasitans i farad. Nå gir `kondensatorspenning(1, 1, 1, 1, 1)` tallet 5.0. Det er komponentene fra fane 4.4 og $s=1$. Med disse komponentene er $V_C(s)=10/(s(s^2+2s+2))$, så svaret skal være $10/(1\cdot 5)=2$. Sammenlign hver linje i programmet med reglene, og rett den linjen som ikke stemmer.

```{.py-exercise}
#| label: laplace-impulse-voltage-divider
#| caption: Spenningsdeling i kretsen
#| task: "Programmet skal regne ut transformen V_C(s) av kondensatorspenningen i kretsen i fane 4.4, men for vilkårlige komponenter. R1 og L står i serie, og R2 og C står i parallell. Kilden gir 10 V fra t = 0, så V(s) = 10/s. Fra fane 4.4 har vi tre regler. I serie legger vi sammen impedansene, så Z1 = R1 + sL. For parallellkoblingen legger vi sammen de omvendte impedansene, så 1/Zp = 1/R2 + sC. Spenningsdeling gir V_C(s) = Zp/(Z1 + Zp) * V(s). Alle argumentene er positive tall, med motstand i ohm, induktans i henry og kapasitans i farad. Nå gir kondensatorspenning(1, 1, 1, 1, 1) tallet 5.0. Det er komponentene fra fane 4.4 og s = 1. Med disse komponentene er V_C(s) = 10/(s(s^2 + 2s + 2)), så svaret skal være 10/(1*5) = 2. Sammenlign hver linje i programmet med reglene, og rett den linjen som ikke stemmer."
def kondensatorspenning(R1, L, R2, C, s):
    V = 10/s                  # kilden gir 10 V fra t = 0
    Z1 = R1 + s*L             # R1 og L i serie
    Zp = R2 + 1/(s*C)         # R2 og C i parallell
    return Zp/(Z1 + Zp)*V     # spenningsdeling

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(kondensatorspenning(1, 1, 1, 1, 1)), "Med verdiene fra fane 4.4 skal kondensatorspenning(1, 1, 1, 1, 1) gi 10/(1*(1 + 2 + 2)) = 2. Hva er 1/Zp, og hva er da Zp, når R2 og C står i parallell?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(kondensatorspenning(1, 1, 1, 1, 2)), "kondensatorspenning(1, 1, 1, 1, 2) skal gi 10/(2*(4 + 4 + 2)) = 0.5."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(kondensatorspenning(2, 1, 4, 1, 2)), "Med R1 = 2, L = 1, R2 = 4, C = 1 og s = 2 er Z1 = 4 og 1/Zp = 1/4 + 2 = 9/4, så Zp = 4/9. Da skal kondensatorspenning(2, 1, 4, 1, 2) gi (4/9)/(4 + 4/9) * 10/2 = 0.5."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (5/44)) < 1e-8)(kondensatorspenning(1, 2, 3, 0.5, 4)), "Med R1 = 1, L = 2, R2 = 3, C = 0.5 og s = 4 er Z1 = 9 og Zp = 3/7. Da skal kondensatorspenning(1, 2, 3, 0.5, 4) gi 5/44, omtrent 0.114."

## RIGHT ##
def kondensatorspenning(R1, L, R2, C, s):
    V = 10/s                  # kilden gir 10 V fra t = 0
    Z1 = R1 + s*L             # R1 og L i serie
    Zp = 1/(1/R2 + s*C)       # R2 og C i parallell
    return Zp/(Z1 + Zp)*V     # spenningsdeling

## WRONG ##
def kondensatorspenning(R1, L, R2, C, s):
    V = 10/s                  # kilden gir 10 V fra t = 0
    Z1 = R1 + s*L             # R1 og L i serie
    Zp = 1/R2 + s*C           # R2 og C i parallell
    return Zp/(Z1 + Zp)*V     # spenningsdeling
```
#### 5. Når er responsen størst?

I fane 4.1 fant vi responsen på trekantpulsen ved å legge sammen forsinkede kopier av rampesvaret $g(t)=-\frac34+\frac t2+e^{-t}-\frac14e^{-2t}$. Programmet gjør det samme for en puls som er satt sammen av ramper, og finner toppen. Listen `knekker` er som i oppgave 3: ett par `(d, w)` for hver rampe $w\,r(t-d)$ i pulsen. Responsen er $y(t)=\sum w\,g(t-d)$, der hver kopi $g(t-d)$ skal være null før tiden $d$. Programmet regner ut $y$ i 1001 tidspunkter fra 0 til 10 s med `np.linspace`. Så finner det plassen til den største verdien med `np.argmax`, som i fane 4.4, og returnerer paret `(t, y)` med tidspunktet og verdien i toppen. Nå gir `toppunkt([(0, 3), (1, -4), (4, 1)])` omtrent `(3.45, 0.739)`. Figuren i fane 4.1 har toppen omtrent 0,902 ved $t\approx 2{,}63$ s, så svaret skal være omtrent `(2.63, 0.902)`. Hva gir leddet for en kopi når $t<d$? Sammenlign med funksjonen `g` i fane 4.1, og rett programmet. La tidspunktene `t` stå som de er.

```{.py-exercise}
#| label: laplace-impulse-peak-response
#| caption: Når er responsen størst?
#| task: "I fane 4.1 fant vi responsen på trekantpulsen ved å legge sammen forsinkede kopier av rampesvaret g(t) = -3/4 + t/2 + e^(-t) - e^(-2t)/4. Programmet gjør det samme for en puls som er satt sammen av ramper, og finner toppen. Listen knekker er som i oppgave 3: ett par (d, w) for hver rampe w r(t - d) i pulsen. Responsen er y(t) = summen av w g(t - d), der hver kopi g(t - d) skal være null før tiden d. Programmet regner ut y i 1001 tidspunkter fra 0 til 10 s med np.linspace. Så finner det plassen til den største verdien med np.argmax, som i fane 4.4, og returnerer paret (t, y) med tidspunktet og verdien i toppen. Nå gir toppunkt([(0, 3), (1, -4), (4, 1)]) omtrent (3.45, 0.739). Figuren i fane 4.1 har toppen omtrent 0,902 ved t omtrent 2,63 s, så svaret skal være omtrent (2.63, 0.902). Hva gir leddet for en kopi når t < d? Sammenlign med funksjonen g i fane 4.1, og rett programmet. La tidspunktene t stå som de er."
import numpy as np

def toppunkt(knekker):
    t = np.linspace(0, 10, 1001)
    y = np.zeros(len(t))
    for d, w in knekker:
        # Legg til en kopi av rampesvaret g, forsinket med d
        x = t - d
        y = y + w*(-3/4 + x/2 + np.exp(-x) - np.exp(-2*x)/4)
    k = np.argmax(y)
    return t[k], y[k]

## TESTS ##
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (2,)) and len(v) == 2 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) for a in v) and abs(v[0] - 2.63) < 0.02 and abs(v[1] - 0.90201) < 1e-3)(toppunkt([(0, 3), (1, -4), (4, 1)])), "For trekanten i fane 4.1 skal toppunkt([(0, 3), (1, -4), (4, 1)]) gi omtrent (2.63, 0.902), som i figuren der. Hva skal en forsinket kopi g(t - d) være før tiden d?"
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (2,)) and len(v) == 2 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) for a in v) and abs(v[0] - 4.63) < 0.02 and abs(v[1] - 0.90201) < 1e-3)(toppunkt([(2, 3), (3, -4), (6, 1)])), "toppunkt([(2, 3), (3, -4), (6, 1)]) er den samme trekanten to sekunder senere. Den skal gi omtrent (4.63, 0.902)."
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (2,)) and len(v) == 2 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) for a in v) and abs(v[0] - 3.40) < 0.02 and abs(v[1] - 0.43645) < 1e-3)(toppunkt([(0, 1), (1, -1), (3, -1), (4, 1)])), "toppunkt([(0, 1), (1, -1), (3, -1), (4, 1)]) skal gi omtrent (3.40, 0.436). Denne pulsen stiger til 1, ligger flat fra 1 til 3 s og går ned til 0 ved 4 s."
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "shape", None) == (2,)) and len(v) == 2 and all(isinstance(a, __import__('numbers').Real) and not isinstance(a, bool) for a in v) and abs(v[0] - 4.19) < 0.02 and abs(v[1] - 1.10792) < 1e-3)(toppunkt([(0, 1), (3, -2), (6, 1)])), "En langsom trekant med topp 3 ved t = 3 og slutt ved t = 6: toppunkt([(0, 1), (3, -2), (6, 1)]) skal gi omtrent (4.19, 1.108)."

## RIGHT ##
import numpy as np

def toppunkt(knekker):
    t = np.linspace(0, 10, 1001)
    y = np.zeros(len(t))
    for d, w in knekker:
        # Legg til en kopi av rampesvaret g, forsinket med d og null før d
        x = np.maximum(t - d, 0)
        y = y + w*(-3/4 + x/2 + np.exp(-x) - np.exp(-2*x)/4)
    k = np.argmax(y)
    return t[k], y[k]

## WRONG ##
import numpy as np

def toppunkt(knekker):
    t = np.linspace(0, 10, 1001)
    y = np.zeros(len(t))
    for d, w in knekker:
        # Legg til en kopi av rampesvaret g, forsinket med d
        x = np.maximum(t, 0) - d
        y = y + w*(-3/4 + x/2 + np.exp(-x) - np.exp(-2*x)/4)
    k = np.argmax(y)
    return t[k], y[k]
```
### 6. Feilsøking – Den deriverte på to måter {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Signalet i fane 4.3 hopper fra 0 til 1 ved $t=0$. Programmet finner transformen av den deriverte $f'$ på to måter. Den første bruker regelen for derivasjon med $F(s)$ fra fane 4.3. Den andre leser av den skrå delen og impulsene 1, 3 og $-8$ i figuren der. De to tallene skal være like for hver $s$. For store $s$ teller nesten bare det som skjer ved $t=0$, så begge skal nærme seg 1. Startkoden gir i stedet en forskjell på nøyaktig 1. Hvilket signal har transform 1? Kjør også med $s=0{,}5$.

```{.pyodide-python}
#| label: laplace-impulse-debug
#| task: "Signalet i fane 4.3 hopper fra 0 til 1 ved t = 0. Programmet finner transformen av den deriverte f' på to måter. Den første bruker regelen for derivasjon med F(s) fra fane 4.3. Den andre leser av den skrå delen og impulsene 1, 3 og -8 i figuren der. De to tallene skal være like for hver s. For store s teller nesten bare det som skjer ved t = 0, så begge skal nærme seg 1. Startkoden gir i stedet en forskjell på nøyaktig 1. Hvilket signal har transform 1? Kjør også med s = 0,5. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

def fra_formel(s):
    # F(s) for signalet i fane 4.3
    return 1/s + (3/s + 2/s**2)*np.exp(-2*s) - (8/s + 2/s**2)*np.exp(-4*s)

def fra_hopp(s):
    # Den skrå delen av f' og impulsene 1, 3 og -8 ved t = 0, 2 og 4
    skraa = 2*(np.exp(-2*s) - np.exp(-4*s))/s
    return skraa + 1 + 3*np.exp(-2*s) - 8*np.exp(-4*s)

startverdi = 1
for s in (1, 2, 4):
    regel = s*fra_formel(s) - startverdi
    print(f"s = {s}: fra regelen {regel:.3f}, fra hoppene {fra_hopp(s):.3f}")
```
