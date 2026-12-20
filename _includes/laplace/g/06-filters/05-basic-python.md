I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Til desibel

Fullfør `desibel(K)`, som gjør om et amplitudeforhold til desibel slik fane 6.1 viser. Her er $K>0$ forholdet mellom utgangs- og inngangsamplituden. Returner ett tall, $20\log_{10}K$. Bruk `math.log10`. Hvorfor 20 og ikke 10? Desibel er egentlig definert for et forhold mellom effekter, $10\log_{10}(P_{\mathrm{ut}}/P_{\mathrm{inn}})$. Effekten er proporsjonal med amplituden i andre. For et amplitudeforhold blir det derfor $10\log_{10}(K^2)=20\log_{10}K$. For eksempel skal `desibel(0.1)` gi $-20$, fordi $\log_{10}0{,}1=-1$.

```{py-exercise}
#| label: laplace-g-filters-desibel
#| caption: Til desibel
#| task: "Fullfør desibel(K), som gjør om et amplitudeforhold til desibel slik fane 6.1 viser. Her er K > 0 forholdet mellom utgangs- og inngangsamplituden. Returner ett tall, 20·log10(K). Bruk math.log10. Hvorfor 20 og ikke 10? Desibel er egentlig definert for et forhold mellom effekter, 10·log10(P_ut/P_inn). Effekten er proporsjonal med amplituden i andre. For et amplitudeforhold blir det derfor 10·log10(K²) = 20·log10(K). For eksempel skal desibel(0.1) gi -20, fordi log10(0,1) = -1."
import math

def desibel(K):
    # Returner forsterkningen i desibel.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-20.0)) < 1e-8)(desibel(0.1)), "desibel(0.1) skal gi -20, fordi log10(0.1) = -1 og faktoren er 20 for et forhold mellom amplituder. Bruk titallslogaritmen math.log10, ikke math.log."
assert all((lambda v, svar: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(desibel(K), svar) for K, svar in ((1, 0.0), (10, 20.0), (100, 40.0))), "desibel(1) skal gi 0, desibel(10) skal gi 20 og desibel(100) skal gi 40. Like amplituder gir 0 dB, og hver tidobling av K legger til 20 dB."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-16.02059991327962)) < 1e-8)(desibel(1/(2*10**0.5))), "desibel(1/(2*10**0.5)) skal gi omtrent -16.02. Det er forsterkningen K = 1/(2√10) ≈ 0.158 fra fane 6.1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-6.020599913279624)) < 1e-8)(desibel(0.5)), "desibel(0.5) skal gi omtrent -6.02. Det er forsterkningen i knekken i fane 6.3."

## RIGHT ##
import math

def desibel(K):
    return 20*math.log10(K)

## WRONG ##
import math

def desibel(K):
    return 10*math.log10(K)
```
#### 2. Demping for flere motstander

Fullfør `dempinger(L, C, motstander)`, som viser hvordan motstanden bestemmer dempingen i høypassfilteret fra fane 6.2. Spolen har induktans $L$ i henry og kondensatoren kapasitans $C$ i farad. Begge er positive og faste. `motstander` er en liste med positive motstander $R$ i ohm. Returner en liste med ett tall for hver motstand, i samme rekkefølge: den relative dempingen $\zeta$. Fra fane 6.2 er

$$
\omega_0=\frac{1}{\sqrt{LC}},\qquad
\zeta=\frac{1}{2\omega_0RC},
$$

med $\omega_0$ i rad/s. Regn ut $\omega_0$ med `math.sqrt` før løkken. Lag en tom liste, gå gjennom `R` i `motstander` med en `for`-løkke og legg til $\zeta$ med `append`. For eksempel bruker fane 6.3 $L=8\,\mathrm{mH}$ og $C=125\,\mu\mathrm F$, altså `L = 0.008` og `C = 0.000125`. Da er $\omega_0=1000$ rad/s og $\zeta=1/(0{,}25R)=4/R$, så `dempinger(0.008, 0.000125, [2, 4, 8])` skal gi `[2, 1, 0.5]`. Med $R=4\,\Omega$ er filteret kritisk dempet. Større motstand gir mindre demping.

```{py-exercise}
#| label: laplace-g-filters-dempinger
#| caption: Demping for flere motstander
#| task: "Fullfør dempinger(L, C, motstander), som viser hvordan motstanden bestemmer dempingen i høypassfilteret fra fane 6.2. Spolen har induktans L i henry og kondensatoren kapasitans C i farad. Begge er positive og faste. motstander er en liste med positive motstander R i ohm. Returner en liste med ett tall for hver motstand, i samme rekkefølge: den relative dempingen ζ. Fra fane 6.2 er ω0 = 1/√(LC) og ζ = 1/(2·ω0·R·C), med ω0 i rad/s. Regn ut ω0 med math.sqrt før løkken. Lag en tom liste, gå gjennom R i motstander med en for-løkke og legg til ζ med append. For eksempel bruker fane 6.3 L = 8 mH og C = 125 µF, altså L = 0.008 og C = 0.000125. Da er ω0 = 1000 rad/s og ζ = 1/(0,25·R) = 4/R, så dempinger(0.008, 0.000125, [2, 4, 8]) skal gi [2, 1, 0.5]. Med R = 4 Ω er filteret kritisk dempet. Større motstand gir mindre demping."
import math

def dempinger(L, C, motstander):
    # Regn ut egenvinkelfrekvensen og lag en tom liste.
    # Gå gjennom motstandene og legg til dempingen for hver R.
    # Returner listen.
    pass

## TESTS ##
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(dempinger(0.008, 0.000125, [2, 4, 8]), [2, 1, 0.5]), "dempinger(0.008, 0.000125, [2, 4, 8]) skal gi [2, 1, 0.5]. Her er ω0 = 1/√(LC) = 1000 rad/s, uten noen 2π, og ζ = 1/(2·ω0·R·C) for hver R. Pass på parentesene rundt hele nevneren."
assert all((lambda v, n: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == n)(dempinger(1, 1, m), len(m)) for m in ([3], [1, 2, 3, 4, 5])), "Svaret skal være en liste med ett tall for hver motstand. dempinger(1, 1, [3]) skal gi en liste med ett tall, og fem motstander skal gi fem tall. Bruk append inne i løkken og return etter løkken."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(dempinger(0.1, 0.001, [5, 50]), [1, 0.1]), "dempinger(0.1, 0.001, [5, 50]) skal gi [1, 0.1]. Her er ω0 = 1/√(0.1·0.001) = 100 rad/s. Ti ganger så stor motstand gir en tidel av dempingen."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(dempinger(1, 4, [0.25, 10]), [1, 0.025]), "dempinger(1, 4, [0.25, 10]) skal gi [1, 0.025]. Her er ω0 = 1/√(1·4) = 0.5 rad/s. Bruk både L og C, og ta kvadratroten av hele produktet LC."

## RIGHT ##
import math

def dempinger(L, C, motstander):
    w0 = 1 / math.sqrt(L*C)
    zeta = []
    for R in motstander:
        zeta.append(1 / (2*w0*R*C))
    return zeta

## WRONG ##
import math

def dempinger(L, C, motstander):
    w0 = 1 / (2*math.pi*math.sqrt(L*C))
    zeta = []
    for R in motstander:
        zeta.append(1 / (2*w0*R*C))
    return zeta
```
#### 3. Hele desibelkurven

Fullfør `desibelkurve(w, w0)`, som regner ut kurven i det nederste panelet i fane 6.3 for mange vinkelfrekvenser på én gang. Filteret er $H(s)=s^2/(s+\omega_0)^2$, og `w0` er knekkfrekvensen $\omega_0>0$ i rad/s. `w` er en NumPy-array med positive vinkelfrekvenser $\omega$ i rad/s. Returner en NumPy-array med ett tall for hver verdi i `w`: forsterkningen $20\log_{10}K$ i desibel, der $K=|H(j\omega)|$ som i fane 6.1. Sett `s = 1j*w`. Da blir `s` en array med de komplekse tallene $j\omega$. Regn ut $H(s)$ for hele arrayen, finn lengden av hvert komplekst tall med `np.abs` og bruk `np.log10`. Disse funksjonene virker på hele arrayen, så du trenger ingen løkke. For eksempel er $K=1/2$ i knekken. Da skal `desibelkurve(np.array([1000.0]), 1000)` gi en array med ett tall, omtrent $-6{,}02$. Med tre frekvenser skal `desibelkurve(np.array([100.0, 1000.0, 10000.0]), 1000)` gi omtrent `[-40.09, -6.02, -0.09]`.

```{py-exercise}
#| label: laplace-g-filters-desibelkurve
#| caption: Hele desibelkurven
#| task: "Fullfør desibelkurve(w, w0), som regner ut kurven i det nederste panelet i fane 6.3 for mange vinkelfrekvenser på én gang. Filteret er H(s) = s²/(s + ω0)², og w0 er knekkfrekvensen ω0 > 0 i rad/s. w er en NumPy-array med positive vinkelfrekvenser ω i rad/s. Returner en NumPy-array med ett tall for hver verdi i w: forsterkningen 20·log10(K) i desibel, der K = |H(jω)| som i fane 6.1. Sett s = 1j*w. Da blir s en array med de komplekse tallene jω. Regn ut H(s) for hele arrayen, finn lengden av hvert komplekst tall med np.abs og bruk np.log10. Disse funksjonene virker på hele arrayen, så du trenger ingen løkke. For eksempel er K = 1/2 i knekken. Da skal desibelkurve(np.array([1000.0]), 1000) gi en array med ett tall, omtrent -6,02. Med tre frekvenser skal desibelkurve(np.array([100.0, 1000.0, 10000.0]), 1000) gi omtrent [-40.09, -6.02, -0.09]."
import numpy as np

def desibelkurve(w, w0):
    # Lag de komplekse tallene s = jω for alle vinkelfrekvensene.
    # Regn ut H(s) og forsterkningen K = |H(jω)|.
    # Returner forsterkningen i desibel.
    pass

## TESTS ##
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(desibelkurve(__import__('numpy').array([1000.0]), 1000), [-6.020599913279624]), "desibelkurve(np.array([1000.0]), 1000) skal gi en array med ett tall, omtrent -6.02. I knekken er K = |H(1000j)| = 1/2. Sett s = 1j*w, regn ut H, bruk np.abs(H) for K og returner 20*np.log10(K)."
assert all((lambda v, n: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == n)(desibelkurve(__import__('numpy').linspace(10.0, 100000.0, n), 1000), n) for n in (1, 5, 50)), "Svaret skal ha ett tall for hver vinkelfrekvens i w. Med 50 frekvenser i w skal du returnere 50 tall. Regn med hele arrayen w, ikke bare ett tall fra den."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(desibelkurve(__import__('numpy').array([1.0, 10.0, 100.0]), 10), [-40.08642748040246, -6.020599913279624, -0.08642748040246]), "desibelkurve(np.array([1.0, 10.0, 100.0]), 10) skal gi omtrent [-40.09, -6.02, -0.09]. Det er det samme som for w0 = 1000 ved 100, 1000 og 10000 rad/s. Bruk w0 fra parameteren."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(desibelkurve(__import__('numpy').array([1.0, 2.0, 4.0]), 2), [-13.979400086720377, -6.020599913279624, -1.9382002601611281]), "desibelkurve(np.array([1.0, 2.0, 4.0]), 2) skal gi omtrent [-13.98, -6.02, -1.94], altså K = 0.2, 0.5 og 0.8. Uten j i s blir K for liten. Svarene skal være reelle tall, så ta np.abs før logaritmen."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, svar)))(desibelkurve(__import__('numpy').logspace(0, 4, 9), 50), list(40*__import__('numpy').log10(__import__('numpy').logspace(0, 4, 9)/__import__('numpy').sqrt(50**2 + __import__('numpy').logspace(0, 4, 9)**2)))), "desibelkurve(np.logspace(0, 4, 9), 50) skal stemme med 40·log10(ω/√(50² + ω²)), formelen fra fane 6.3 med knekken ved 50 rad/s."

## RIGHT ##
import numpy as np

def desibelkurve(w, w0):
    s = 1j*w
    H = s**2 / (s + w0)**2
    K = np.abs(H)
    return 20*np.log10(K)

## WRONG ##
import numpy as np

def desibelkurve(w, w0):
    s = w
    H = s**2 / (s + w0)**2
    K = np.abs(H)
    return 20*np.log10(K)
```
#### 4. Finn grensefrekvensen

Funksjonen `grensefrekvens(w0)` skal finne grensefrekvensen til høypassfilteret $H(s)=s^2/(s+\omega_0)^2$ fra fane 6.3. Her er `w0` knekkfrekvensen $\omega_0>0$ i rad/s. Grensefrekvensen er vinkelfrekvensen der $K=1/\sqrt2$, altså der forsterkningen er $20\log_{10}(1/\sqrt2)\approx-3{,}01$ dB. Den er ikke knekkfrekvensen, der $K=1/2$ og forsterkningen er $-6{,}02$ dB. Programmet lager først en tabell: 9901 vinkelfrekvenser fra $\omega_0/10$ til $10\omega_0$ med `np.linspace`, og forsterkningen `KdB` i desibel for hver av dem, som i oppgave 3. Så skal det velge frekvensen der `KdB` ligger nærmest `grense`, som er $-3{,}01$ dB, og returnere den som ett tall. `np.argmin(a)` gir plassen (indeksen) til det minste tallet i arrayen `a`. Nå returnerer koden alltid den laveste frekvensen i tabellen. For eksempel gir `grensefrekvens(1000)` tallet 100, men svaret skal være omtrent 1554 rad/s, som i fane 6.3. Endre linjen som regner ut indeksen `k`. Tenk på hvilket fortegn `KdB - grense` har når forsterkningen ligger langt under grensen.

```{py-exercise}
#| label: laplace-g-filters-grensefrekvens
#| caption: Finn grensefrekvensen
#| task: "Funksjonen grensefrekvens(w0) skal finne grensefrekvensen til høypassfilteret H(s) = s²/(s + ω0)² fra fane 6.3. Her er w0 knekkfrekvensen ω0 > 0 i rad/s. Grensefrekvensen er vinkelfrekvensen der K = 1/√2, altså der forsterkningen er 20·log10(1/√2) ≈ -3,01 dB. Den er ikke knekkfrekvensen, der K = 1/2 og forsterkningen er -6,02 dB. Programmet lager først en tabell: 9901 vinkelfrekvenser fra ω0/10 til 10·ω0 med np.linspace, og forsterkningen KdB i desibel for hver av dem, som i oppgave 3. Så skal det velge frekvensen der KdB ligger nærmest grense, som er -3,01 dB, og returnere den som ett tall. np.argmin(a) gir plassen (indeksen) til det minste tallet i arrayen a. Nå returnerer koden alltid den laveste frekvensen i tabellen. For eksempel gir grensefrekvens(1000) tallet 100, men svaret skal være omtrent 1554 rad/s, som i fane 6.3. Endre linjen som regner ut indeksen k. Tenk på hvilket fortegn KdB - grense har når forsterkningen ligger langt under grensen."
import numpy as np

def grensefrekvens(w0):
    w = np.linspace(w0/10, 10*w0, 9901)
    s = 1j*w
    KdB = 20*np.log10(np.abs(s**2 / (s + w0)**2))
    grense = 20*np.log10(1/np.sqrt(2))
    k = np.argmin(KdB - grense)
    return w[k]

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5537739740300374*1000)) < 5)(grensefrekvens(1000)), "grensefrekvens(1000) skal gi omtrent 1554, som i fane 6.3. Langt under grensen er KdB - grense et stort negativt tall, så np.argmin(KdB - grense) velger den laveste frekvensen. Du vil ha frekvensen der avstanden mellom KdB og grensen er minst, uansett om KdB ligger over eller under."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5537739740300374)) < 0.005)(grensefrekvens(1)), "grensefrekvens(1) skal gi omtrent 1.554. Grensefrekvensen er √(1+√2)·w0 ≈ 1.554·w0, litt over knekken w0."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 1.5537739740300374*w0) < 0.005*w0)(grensefrekvens(w0)) for w0 in (2, 50, 20000)), "grensefrekvens(w0) skal gi omtrent 1.554·w0 for alle w0 > 0, for eksempel 77.7 for w0 = 50 og 31075 for w0 = 20000. Returner ett tall, w[k], ikke hele arrayen."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and 1.3*w0 < v < 1.8*w0)(grensefrekvens(w0)) for w0 in (10, 300)), "Grensefrekvensen ligger over knekken. I knekken w0 er forsterkningen -6.02 dB, og først ved omtrent 1.554·w0 har den steget til -3.01 dB. grensefrekvens(10) skal ligge mellom 13 og 18."

## RIGHT ##
import numpy as np

def grensefrekvens(w0):
    w = np.linspace(w0/10, 10*w0, 9901)
    s = 1j*w
    KdB = 20*np.log10(np.abs(s**2 / (s + w0)**2))
    grense = 20*np.log10(1/np.sqrt(2))
    k = np.argmin(np.abs(KdB - grense))
    return w[k]

## WRONG ##
import numpy as np

def grensefrekvens(w0):
    w = np.linspace(w0/10, 10*w0, 9901)
    s = 1j*w
    KdB = 20*np.log10(np.abs(s**2 / (s + w0)**2))
    grense = 20*np.log10(1/np.sqrt(2))
    k = np.argmin(np.abs(KdB) - grense)
    return w[k]
```
#### 5. Forsterkning ved resonans

Funksjonen `resonansforsterkning(L, C, motstander)` skal vise hva som skjer med filteret fra fane 6.2 når vi gjør dempingen mindre og mindre. Spolen $L$ (i henry) og kondensatoren $C$ (i farad) er faste, og `motstander` er en liste med motstander $R$ i ohm. For hver $R$ setter programmet $s=j\omega_0$ inn i

$$
H(s)=\frac{s^2}{s^2+s/(RC)+1/(LC)},
$$

der $\omega_0=1/\sqrt{LC}$ er egenvinkelfrekvensen i rad/s. Så legger det forsterkningen $20\log_{10}|H(j\omega_0)|$ i desibel til i en liste, og til slutt returnerer det listen. Fane 6.4 viser at $H(j\omega_0)=j/(2\zeta)$. Svaret skal derfor bli $20\log_{10}(1/(2\zeta))$, der $\zeta$ er dempingen fra oppgave 2. Stor $R$ gir liten demping og stor forsterkning. For eksempel er $\omega_0=1000$ rad/s med `L = 0.008` og `C = 0.000125` fra fane 6.3. Da skal `resonansforsterkning(0.008, 0.000125, [8, 80, 800])` gi `[0, 20, 40]`. Dempingen er da $\zeta=0{,}5$, $0{,}05$ og $0{,}005$, så $|H(j\omega_0)|=1/(2\zeta)$ er 1, 10 og 100. Startkoden gir i stedet omtrent `[-31.8, -31.7, -31.7]`, nesten det samme for alle motstandene. Da kan ikke $s$ være $j\omega_0$. Regn ut $\omega_0=1/\sqrt{LC}$ for eksempelet selv, og sammenlign med tallet som linjen for `w0` gir. Hvilken størrelse fra fane 6.1 regner den linjen ut?

```{py-exercise}
#| label: laplace-g-filters-resonansforsterkning
#| caption: Forsterkning ved resonans
#| task: "Funksjonen resonansforsterkning(L, C, motstander) skal vise hva som skjer med filteret fra fane 6.2 når vi gjør dempingen mindre og mindre. Spolen L (i henry) og kondensatoren C (i farad) er faste, og motstander er en liste med motstander R i ohm. For hver R setter programmet s = jω0 inn i H(s) = s²/(s² + s/(RC) + 1/(LC)), der ω0 = 1/√(LC) er egenvinkelfrekvensen i rad/s. Så legger det forsterkningen 20·log10|H(jω0)| i desibel til i en liste, og til slutt returnerer det listen. Fane 6.4 viser at H(jω0) = j/(2ζ). Svaret skal derfor bli 20·log10(1/(2ζ)), der ζ er dempingen fra oppgave 2. Stor R gir liten demping og stor forsterkning. For eksempel er ω0 = 1000 rad/s med L = 0.008 og C = 0.000125 fra fane 6.3. Da skal resonansforsterkning(0.008, 0.000125, [8, 80, 800]) gi [0, 20, 40]. Dempingen er da ζ = 0,5, 0,05 og 0,005, så |H(jω0)| = 1/(2ζ) er 1, 10 og 100. Startkoden gir i stedet omtrent [-31.8, -31.7, -31.7], nesten det samme for alle motstandene. Da kan ikke s være jω0. Regn ut ω0 = 1/√(LC) for eksempelet selv, og sammenlign med tallet som linjen for w0 gir. Hvilken størrelse fra fane 6.1 regner den linjen ut?"
import numpy as np

def resonansforsterkning(L, C, motstander):
    w0 = 1/(2*np.pi*np.sqrt(L*C))
    s = 1j*w0
    forsterkning = []
    for R in motstander:
        H = s**2 / (s**2 + s/(R*C) + 1/(L*C))
        forsterkning.append(20*np.log10(abs(H)))
    return forsterkning

## TESTS ##
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-6 for x, y in zip(v, svar)))(resonansforsterkning(0.008, 0.000125, [8, 80, 800]), [0, 20, 40]), "resonansforsterkning(0.008, 0.000125, [8, 80, 800]) skal gi [0, 20, 40]. Her er ω0 = 1/√(LC) = 1000 rad/s. Tallet 1/(2π√(LC)) ≈ 159 er frekvensen i hertz, ikke vinkelfrekvensen. Med s = jω0 blir H(jω0) = j/(2ζ), og |H| blir 1, 10 og 100."
assert all((lambda v, n: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == n)(resonansforsterkning(1, 1, m), len(m)) for m in ([2], [1, 2, 3, 4])), "Svaret skal være en liste med ett tall for hver motstand. resonansforsterkning(1, 1, [2]) skal gi ett tall, og fire motstander skal gi fire tall."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-6 for x, y in zip(v, svar)))(resonansforsterkning(0.1, 0.001, [5, 100]), [-6.020599913279624, 20.0]), "resonansforsterkning(0.1, 0.001, [5, 100]) skal gi omtrent [-6.02, 20]. Her er ω0 = 1/√(LC) = 100 rad/s. R = 5 Ω gir ζ = 1, og da er |H(jω0)| = 1/(2ζ) = 1/2. Regn ut w0 fra L og C."
assert (lambda v, svar: (isinstance(v, (list, tuple)) or getattr(v, 'ndim', 0) == 1) and len(v) == len(svar) and all(isinstance(x, __import__('numbers').Real) and not isinstance(x, bool) and abs(x - y) < 1e-6 for x, y in zip(v, svar)))(resonansforsterkning(1, 0.25, [1, 10, 100]), [-6.020599913279624, 13.979400086720377, 33.979400086720375]), "Med L = 1 og C = 0.25 er ω0 = 1/√(LC) = 2 rad/s og ζ = 1/R. resonansforsterkning(1, 0.25, [1, 10, 100]) skal derfor gi omtrent [-6.02, 13.98, 33.98], altså 20·log10(R/2)."

## RIGHT ##
import numpy as np

def resonansforsterkning(L, C, motstander):
    w0 = 1/np.sqrt(L*C)
    s = 1j*w0
    forsterkning = []
    for R in motstander:
        H = s**2 / (s**2 + s/(R*C) + 1/(L*C))
        forsterkning.append(20*np.log10(abs(H)))
    return forsterkning

## WRONG ##
import numpy as np

def resonansforsterkning(L, C, motstander):
    w0 = 2*np.pi/np.sqrt(L*C)
    s = 1j*w0
    forsterkning = []
    for R in motstander:
        H = s**2 / (s**2 + s/(R*C) + 1/(L*C))
        forsterkning.append(20*np.log10(abs(H)))
    return forsterkning
```
### 6. Feilsøking – Et filter som forsterker {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bygger høypassfilteret fra fane 6.3 med en motstand på 4 Ω og begge knekkene ved 1000 rad/s. Programmet velger kondensator og spole og regner ut forsterkningen i desibel. Filteret skal være kritisk dempet. Da holder forsterkningen seg under 0 dB, med omtrent −6,02 dB i knekken og −3,01 dB ved 1554 rad/s. Utskriften viser i stedet 0 dB i knekken og mer enn 0 dB ved 1554 rad/s. Finn feilen. Kjør også med 10 Ω. Da endres komponentene, men forsterkningen skal bli den samme.

```{pyodide-python}
#| label: debug-laplace-g-filters
#| task: "Vi bygger høypassfilteret fra fane 6.3 med en motstand på 4 Ω og begge knekkene ved 1000 rad/s. Programmet velger kondensator og spole og regner ut forsterkningen i desibel. Filteret skal være kritisk dempet. Da holder forsterkningen seg under 0 dB, med omtrent −6,02 dB i knekken og −3,01 dB ved 1554 rad/s. Utskriften viser i stedet 0 dB i knekken og mer enn 0 dB ved 1554 rad/s. Finn feilen. Kjør også med 10 Ω. Da endres komponentene, men forsterkningen skal bli den samme. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

R = 4         # motstand i ohm
knekk = 1000  # begge knekkene i rad/s
C = 1/(knekk*R)
L = 1/(knekk**2*C)
print(f"C = {1e6*C:.1f} µF og L = {1e3*L:.1f} mH")
for omega in [100, 1000, 1554]:
    s = 1j*omega
    H = s**2 / (s**2 + s/(R*C) + 1/(L*C))
    print(f"{omega} rad/s: {20*np.log10(np.abs(H)):.2f} dB")
```
