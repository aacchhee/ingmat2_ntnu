I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Rate fra én måling

Funksjonen `rate_fra_maaling(t, maalt)` skal gi et første anslag på avkjølingsraten $k$ fra én måling, slik vi gjør med kalkulator i fane 4.2. Målingen `maalt` er temperaturen i °C etter `t` minutter. Modellen er $T(t)=20+60e^{-kt}$. Løser vi $\text{maalt}=20+60e^{-kt}$ for $k$, får vi

$$
k=-\frac{\ln\big((\text{maalt}-20)/60\big)}{t}.
$$

Returner $k$ som et tall. Bruk `math.log` for den naturlige logaritmen $\ln$. Tiden `t` er positiv, og `maalt` ligger mellom 20 og 80. For eksempel skal `rate_fra_maaling(10, 42)` gi omtrent 0,1003, som i fane 4.2.

```{.py-exercise}
#| label: optimisation-models-rate-from-reading
#| caption: Rate fra én måling
#| task: "Funksjonen rate_fra_maaling(t, maalt) skal gi et første anslag på avkjølingsraten k fra én måling, slik vi gjør med kalkulator i fane 4.2. Målingen maalt er temperaturen i °C etter t minutter. Modellen er T(t) = 20 + 60e^(-kt). Løser vi maalt = 20 + 60e^(-kt) for k, får vi k = -ln((maalt - 20)/60)/t. Returner k som et tall. Bruk math.log for den naturlige logaritmen ln. Tiden t er positiv, og maalt ligger mellom 20 og 80. For eksempel skal rate_fra_maaling(10, 42) gi omtrent 0,1003, som i fane 4.2."
import math

def rate_fra_maaling(t, maalt):
    # Finn hvor mange grader kaffen er varmere enn rommet.
    # Bruk formelen for k og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.10033021088637847) < 1e-8)(rate_fra_maaling(10, 42)), "rate_fra_maaling(10, 42) skal gi omtrent 0,1003, som i fane 4.2. Hvor mange grader varmere enn rommet er kaffen ved målingen?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.09668532991557524) < 1e-8)(rate_fra_maaling(5, 57)), "rate_fra_maaling(5, 57) skal gi omtrent 0,0967. Raten skal være positiv når kaffen blir kaldere."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.17328679513998632) < 1e-8)(rate_fra_maaling(4, 50)), "rate_fra_maaling(4, 50) skal gi ln(2)/4 ≈ 0,1733. Etter 4 minutter er halvparten av forskjellen på 60 grader igjen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.05268025782891314) < 1e-8)(rate_fra_maaling(2, 74)), "rate_fra_maaling(2, 74) skal gi omtrent 0,0527. Deler du logaritmen på tiden t?"

## RIGHT ##
import math

def rate_fra_maaling(t, maalt):
    return -math.log((maalt - 20)/60)/t

## WRONG ##
import math

def rate_fra_maaling(t, maalt):
    return -math.log(maalt/80)/t
```
#### 2. Én rate for hver måling

Funksjonen `alle_rater(t, maalt)` skal regne ut ett anslag på $k$ fra hver måling. Da ser vi hvor mye anslagene varierer, som i fane 4.2. `t` og `maalt` er NumPy-arrayer med tider i minutter og temperaturer i °C, og den første målingen er ved $t=0$. Måling nummer $i$ gir anslaget

$$
-\frac{\ln\big((\text{maalt}[i]-20)/60\big)}{t[i]}.
$$

Måling nummer 0 gir ingen rate, fordi vi ikke kan dele på $t=0$. Returner en liste med ett anslag for hver av de andre målingene, i samme rekkefølge. Med fem målinger får du altså fire tall. Bruk en `for`-løkke over `range(1, len(t))`. Den gir tallene 1, 2, …, `len(t) - 1`. Legg til hvert anslag med `append`, og bruk `np.log` for $\ln$. Du kan også returnere en NumPy-array. For eksempel skal `alle_rater(np.array([0, 5, 10]), np.array([80, 57, 42]))` gi omtrent `[0.0967, 0.1003]`. Det er de to anslagene fra fane 4.2.

```{.py-exercise}
#| label: optimisation-models-rate-per-reading
#| caption: Én rate for hver måling
#| task: "Funksjonen alle_rater(t, maalt) skal regne ut ett anslag på k fra hver måling. Da ser vi hvor mye anslagene varierer, som i fane 4.2. t og maalt er NumPy-arrayer med tider i minutter og temperaturer i °C, og den første målingen er ved t = 0. Måling nummer i gir anslaget -ln((maalt[i] - 20)/60)/t[i]. Måling nummer 0 gir ingen rate, fordi vi ikke kan dele på t = 0. Returner en liste med ett anslag for hver av de andre målingene, i samme rekkefølge. Med fem målinger får du altså fire tall. Bruk en for-løkke over range(1, len(t)). Den gir tallene 1, 2, ..., len(t) - 1. Legg til hvert anslag med append, og bruk np.log for ln. Du kan også returnere en NumPy-array. For eksempel skal alle_rater(np.array([0, 5, 10]), np.array([80, 57, 42])) gi omtrent [0.0967, 0.1003]. Det er de to anslagene fra fane 4.2."
import numpy as np

def alle_rater(t, maalt):
    # Lag en tom liste.
    # Gå gjennom målingene fra nummer 1 og legg til anslaget for hver av dem.
    # Returner listen.
    pass

## TESTS ##
assert (lambda r: hasattr(r, "__len__") and len(r) == 2)(alle_rater(__import__("numpy").array([0, 5, 10]), __import__("numpy").array([80, 57, 42]))), "Med tre målinger skal alle_rater gi to anslag, fordi måling nummer 0 ved t = 0 ikke gir noen rate. Starter løkken på 1, og legger du til ett tall for hver måling?"
assert (lambda r: hasattr(r, "__len__") and len(r) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(r, (0.09668532991557524, 0.10033021088637847))))(alle_rater(__import__("numpy").array([0, 5, 10]), __import__("numpy").array([80, 57, 42]))), "alle_rater(np.array([0, 5, 10]), np.array([80, 57, 42])) skal gi omtrent [0.0967, 0.1003], som i fane 4.2. Hvor mange grader varmere enn rommet er kaffen ved hver måling?"
assert (lambda r: hasattr(r, "__len__") and len(r) == 4 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(r, (0.09668532991557524, 0.10033021088637847, 0.10195968031737093, 0.10074515102711323))))(alle_rater(__import__("numpy").array([0, 5, 10, 15, 20]), __import__("numpy").array([80, 57, 42, 33, 28]))), "alle_rater(np.array([0, 5, 10, 15, 20]), np.array([80, 57, 42, 33, 28])) skal gi fire anslag, omtrent [0.0967, 0.1003, 0.1020, 0.1007]. Det er de fem målingene fra fane 4.1."
assert (lambda r: hasattr(r, "__len__") and len(r) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(r, (0.17328679513998632, 0.17328679513998632))))(alle_rater(__import__("numpy").array([0, 4, 8]), __import__("numpy").array([80, 50, 35]))), "alle_rater(np.array([0, 4, 8]), np.array([80, 50, 35])) skal gi to like anslag, ln(2)/4 ≈ 0,1733. Henter du tiden og temperaturen fra samme måling?"

## RIGHT ##
import numpy as np

def alle_rater(t, maalt):
    rater = []
    for i in range(1, len(t)):
        rater.append(-np.log((maalt[i] - 20)/60)/t[i])
    return rater

## WRONG ##
import numpy as np

def alle_rater(t, maalt):
    rater = []
    for i in range(1, len(t)):
        k = -np.log((maalt[i] - 20)/60)/t[i]
    rater.append(k)
    return rater
```
#### 3. Kvadratsum for en rate

Funksjonen `sum_kvadrater(t, maalt, k)` skal regne ut kvadratsummen som viser hvor godt raten $k$ passer til alle målingene, som i det første kodevinduet i fane 4.2. `t` og `maalt` er NumPy-arrayer med tider i minutter og målte temperaturer i °C, og raten `k` er null eller positiv. Regn først ut modellens temperatur $20+60e^{-kt}$ ved alle tidene i `t`. Avviket for hver måling er modell minus måling. Returner summen av de kvadrerte avvikene som ett tall. Bruk `np.exp`, som regner ut eksponentialfunksjonen for hele arrayen på én gang, og `sum`. For eksempel skal `sum_kvadrater(np.array([0, 5, 10]), np.array([80, 77, 76]), 0)` gi 25. Med $k=0$ er modellen 80 grader hele tiden. Avvikene blir 0, 3 og 4, og $0+9+16=25$.

```{.py-exercise}
#| label: optimisation-models-rate-square-sum
#| caption: Kvadratsum for en rate
#| task: "Funksjonen sum_kvadrater(t, maalt, k) skal regne ut kvadratsummen som viser hvor godt raten k passer til alle målingene, som i det første kodevinduet i fane 4.2. t og maalt er NumPy-arrayer med tider i minutter og målte temperaturer i °C, og raten k er null eller positiv. Regn først ut modellens temperatur 20 + 60e^(-kt) ved alle tidene i t. Avviket for hver måling er modell minus måling. Returner summen av de kvadrerte avvikene som ett tall. Bruk np.exp, som regner ut eksponentialfunksjonen for hele arrayen på én gang, og sum. For eksempel skal sum_kvadrater(np.array([0, 5, 10]), np.array([80, 77, 76]), 0) gi 25. Med k = 0 er modellen 80 grader hele tiden. Avvikene blir 0, 3 og 4, og 0 + 9 + 16 = 25."
import numpy as np

def sum_kvadrater(t, maalt, k):
    # Regn ut modellens temperatur ved alle tidene.
    # Trekk fra målingene for å få avvikene.
    # Returner summen av de kvadrerte avvikene.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 25) < 1e-8)(sum_kvadrater(__import__("numpy").array([0, 5, 10]), __import__("numpy").array([80, 77, 76]), 0)), "Med k = 0 er modellen 80 grader hele tiden, så sum_kvadrater(np.array([0, 5, 10]), np.array([80, 77, 76]), 0) skal gi 0 + 9 + 16 = 25. Kvadrerer du hvert avvik før du summerer?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.3698590930999601) < 1e-8)(sum_kvadrater(__import__("numpy").array([5]), __import__("numpy").array([57]), 0.1)), "Fane 4.2 regner ut bidraget fra målingen 57 °C etter fem minutter med k = 0,10. sum_kvadrater(np.array([5]), np.array([57]), 0.1) skal gi omtrent 0,37."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.5399784373524493) < 1e-8)(sum_kvadrater(__import__("numpy").array([0, 5, 10, 15, 20]), __import__("numpy").array([80, 57, 42, 33, 28]), 0.1)), "Med de fem målingene fra fane 4.2 skal sum_kvadrater(t, maalt, 0.1) gi omtrent 0,54."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 735.179455089868) < 1e-8)(sum_kvadrater(__import__("numpy").array([0, 5, 10, 15, 20]), __import__("numpy").array([80, 57, 42, 33, 28]), 0.05)), "Med de fem målingene fra fane 4.2 skal sum_kvadrater(t, maalt, 0.05) gi omtrent 735,18, som kodevinduet i fane 4.2 skriver ut."

## RIGHT ##
import numpy as np

def sum_kvadrater(t, maalt, k):
    modell = 20 + 60*np.exp(-k*t)
    avvik = modell - maalt
    return sum(avvik**2)

## WRONG ##
import numpy as np

def sum_kvadrater(t, maalt, k):
    modell = 20 + 60*np.exp(-k*t)
    avvik = modell - maalt
    return sum(avvik)**2
```
#### 4. Parabel i stedet for linje

Funksjonen `parabel_anslag(t, maalt, t_ny)` skal tilpasse en parabel til målingene og bruke den til å anslå temperaturen ved en ny tid `t_ny`, som i fane 4.1. Nå gjør koden dette med en rett linje i stedet. Den lager én rad $[t_i, 1]$ for hver måling, finner $a$ og $b$ i linjen $at+b$ med `np.linalg.lstsq` og returnerer $a\cdot t_\text{ny}+b$.

Endre koden slik at den tilpasser parabelen $at^2+bt+c$ og returnerer tallet $a\cdot t_\text{ny}^2+b\cdot t_\text{ny}+c$. For parabelen blir raden $[t_i^2, t_i, 1]$, som i fane 4.1. Du må endre tre ting: raden, hvor mange koeffisienter du henter ut, og det som returneres. `t` og `maalt` er NumPy-arrayer med minst tre målinger. Målingene 1, 2 og 5 ved $t=0, 1, 2$ ligger nøyaktig på parabelen $t^2+1$. For dem gir `parabel_anslag(np.array([0, 1, 2]), np.array([1, 2, 5]), 3)` nå linjens anslag, omtrent 6,67. Det skal gi parabelens verdi $3^2+1=10$.

```{.py-exercise}
#| label: optimisation-models-parabola-estimate
#| caption: Parabel i stedet for linje
#| task: "Funksjonen parabel_anslag(t, maalt, t_ny) skal tilpasse en parabel til målingene og bruke den til å anslå temperaturen ved en ny tid t_ny, som i fane 4.1. Nå gjør koden dette med en rett linje i stedet. Den lager én rad [t_i, 1] for hver måling, finner a og b i linjen at + b med np.linalg.lstsq og returnerer a*t_ny + b. Endre koden slik at den tilpasser parabelen at^2 + bt + c og returnerer tallet a*t_ny^2 + b*t_ny + c. For parabelen blir raden [t_i^2, t_i, 1], som i fane 4.1. Du må endre tre ting: raden, hvor mange koeffisienter du henter ut, og det som returneres. t og maalt er NumPy-arrayer med minst tre målinger. Målingene 1, 2 og 5 ved t = 0, 1, 2 ligger nøyaktig på parabelen t^2 + 1. For dem gir parabel_anslag(np.array([0, 1, 2]), np.array([1, 2, 5]), 3) nå linjens anslag, omtrent 6,67. Det skal gi parabelens verdi 3^2 + 1 = 10."
import numpy as np

def parabel_anslag(t, maalt, t_ny):
    # Én rad [t, 1] for hver måling.
    rader = []
    for ti in t:
        rader.append([ti, 1])
    # Koeffisientene i linjen at + b.
    a, b = np.linalg.lstsq(rader, maalt, rcond=None)[0]
    # Linjens anslag ved tiden t_ny.
    return a*t_ny + b

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 10) < 1e-6)(parabel_anslag(__import__("numpy").array([0, 1, 2]), __import__("numpy").array([1, 2, 5]), 3)), "Målingene 1, 2 og 5 ligger på parabelen t² + 1, så parabel_anslag(np.array([0, 1, 2]), np.array([1, 2, 5]), 3) skal gi 10. Har hver rad tre tall, og bruker du alle tre koeffisientene?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 57) < 1e-6)(parabel_anslag(__import__("numpy").array([0, 5, 10]), __import__("numpy").array([80, 57, 42]), 5)), "Gjennom tre målinger går det nøyaktig én parabel. Derfor skal parabel_anslag(np.array([0, 5, 10]), np.array([80, 57, 42]), 5) gi selve målingen 57."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 53) < 1e-6)(parabel_anslag(__import__("numpy").array([0, 5, 10, 15, 20]), __import__("numpy").array([80, 57, 42, 33, 28]), 35)), "Med de fem målingene fra fane 4.1 skal parabelens anslag ved t_ny = 35 bli 53 grader. Linjen gir −16 grader."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 70) < 1e-6)(parabel_anslag(__import__("numpy").array([0, 2, 4, 6]), __import__("numpy").array([80, 70, 64, 62]), 10)), "Målingene 80, 70, 64 og 62 ved t = 0, 2, 4, 6 ligger på parabelen 0,5t² − 6t + 80, så anslaget ved t_ny = 10 skal bli 70. Står koeffisientene i samme rekkefølge som tallene i raden?"

## RIGHT ##
import numpy as np

def parabel_anslag(t, maalt, t_ny):
    rader = []
    for ti in t:
        rader.append([ti**2, ti, 1])
    a, b, c = np.linalg.lstsq(rader, maalt, rcond=None)[0]
    return a*t_ny**2 + b*t_ny + c

## WRONG ##
import numpy as np

def parabel_anslag(t, maalt, t_ny):
    rader = []
    for ti in t:
        rader.append([ti, ti**2, 1])
    a, b, c = np.linalg.lstsq(rader, maalt, rcond=None)[0]
    return a*t_ny**2 + b*t_ny + c
```
#### 5. Gittersøk for en ny kopp

Funksjonen `gittersok_rate(t, maalt, rom)` skal finne avkjølingsraten for en kopp kaffe med gittersøk, som i fane 4.3. Koden prøver de 30 ratene 0,01, 0,02, …, 0,30. For hver rate legger den kvadratsummen i listen `summer`. `np.argmin(summer)` gir plassen til den minste kvadratsummen, og koden returnerer raten på den plassen.

Modellen $20+60e^{-kt}$ i koden passer bare for koppen i fane 4.2, som starter på 80 °C i et rom på 20 °C. Tallet 60 er forskjellen mellom kaffen og rommet ved start. Endre modellen slik at den passer for en kopp som starter på den første målingen `maalt[0]` ved $t=0$, i et rom med temperatur `rom` i °C:

$$
T(t)=\text{rom}+(\text{maalt}[0]-\text{rom})e^{-kt}.
$$

Resten av programmet kan stå som det er. `t` og `maalt` er NumPy-arrayer. En kopp med målingene 90, 58, 41, 32 og 26 ved $t=0, 5, 10, 15, 20$ starter på 90 °C i et rom på 20 °C. For den gir `gittersok_rate(np.array([0, 5, 10, 15, 20]), np.array([90, 58, 41, 32, 26]), 20)` nå 0,10. Den skal gi 0,12.

```{.py-exercise}
#| label: optimisation-models-rate-grid-search
#| caption: Gittersøk for en ny kopp
#| task: "Funksjonen gittersok_rate(t, maalt, rom) skal finne avkjølingsraten for en kopp kaffe med gittersøk, som i fane 4.3. Koden prøver de 30 ratene 0,01, 0,02, ..., 0,30. For hver rate legger den kvadratsummen i listen summer. np.argmin(summer) gir plassen til den minste kvadratsummen, og koden returnerer raten på den plassen. Modellen 20 + 60e^(-kt) i koden passer bare for koppen i fane 4.2, som starter på 80 °C i et rom på 20 °C. Tallet 60 er forskjellen mellom kaffen og rommet ved start. Endre modellen slik at den passer for en kopp som starter på den første målingen maalt[0] ved t = 0, i et rom med temperatur rom i °C: T(t) = rom + (maalt[0] - rom)e^(-kt). Resten av programmet kan stå som det er. t og maalt er NumPy-arrayer. En kopp med målingene 90, 58, 41, 32 og 26 ved t = 0, 5, 10, 15, 20 starter på 90 °C i et rom på 20 °C. For den gir gittersok_rate(np.array([0, 5, 10, 15, 20]), np.array([90, 58, 41, 32, 26]), 20) nå 0,10. Den skal gi 0,12."
import numpy as np

def gittersok_rate(t, maalt, rom):
    rater = np.linspace(0.01, 0.30, 30)
    summer = []
    for k in rater:
        modell = 20 + 60*np.exp(-k*t)
        summer.append(sum((modell - maalt)**2))
    i = np.argmin(summer)
    return rater[i]

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.12) < 1e-8)(gittersok_rate(__import__("numpy").array([0, 5, 10, 15, 20]), __import__("numpy").array([90, 58, 41, 32, 26]), 20)), "Koppen som starter på 90 °C i et rom på 20 °C, skal gi 0,12. Hvor mange grader varmere enn rommet er denne kaffen ved start?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.08) < 1e-8)(gittersok_rate(__import__("numpy").array([0, 5, 10, 15, 20]), __import__("numpy").array([80, 62, 50, 42, 36]), 25)), "gittersok_rate(np.array([0, 5, 10, 15, 20]), np.array([80, 62, 50, 42, 36]), 25) skal gi 0,08. Her er rommet 25 °C. Bruker du rom begge stedene i modellen?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.15) < 1e-8)(gittersok_rate(__import__("numpy").array([0, 2, 4, 6, 8, 10]), __import__("numpy").array([60, 46, 35, 27, 22, 17]), 5)), "En kopp som starter på 60 °C ute i 5 °C, med målinger annethvert minutt, skal gi 0,15: gittersok_rate(np.array([0, 2, 4, 6, 8, 10]), np.array([60, 46, 35, 27, 22, 17]), 5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.09) < 1e-8)(gittersok_rate(__import__("numpy").array([0, 3, 6, 9, 12]), __import__("numpy").array([95, 75, 60, 48, 39]), 10)), "gittersok_rate(np.array([0, 3, 6, 9, 12]), np.array([95, 75, 60, 48, 39]), 10) skal gi 0,09. Her starter kaffen på 95 °C i et rom på 10 °C. Bruker du den første målingen som starttemperatur, og rom begge stedene i modellen?"
assert all((lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(gittersok_rate(__import__("numpy").array(tider), __import__("numpy").array(temperaturer), 20)) for tider, temperaturer, svar in (([0, 5, 10, 15, 20], [80, 57, 42, 33, 28], 0.1), ([0, 10, 20, 30], [80, 56, 42, 33], 0.05))), "Koppen fra fane 4.2 i et rom på 20 °C skal fortsatt gi 0,10. Målingene 80, 56, 42 og 33 ved t = 0, 10, 20, 30 i samme rom skal gi 0,05."

## RIGHT ##
import numpy as np

def gittersok_rate(t, maalt, rom):
    rater = np.linspace(0.01, 0.30, 30)
    summer = []
    for k in rater:
        modell = rom + (maalt[0] - rom)*np.exp(-k*t)
        summer.append(sum((modell - maalt)**2))
    i = np.argmin(summer)
    return rater[i]

## WRONG ##
import numpy as np

def gittersok_rate(t, maalt, rom):
    rater = np.linspace(0.01, 0.30, 30)
    summer = []
    for k in rater:
        modell = rom + maalt[0]*np.exp(-k*t)
        summer.append(sum((modell - maalt)**2))
    i = np.argmin(summer)
    return rater[i]
```
### 6. Feilsøking – En kopp som kjøles for fort {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet prøver 20 avkjølingsrater fra 0,01 til 0,20 for kaffen i fane 4.2. Det skal beholde raten med minst kvadratsum. Som i fane 4.3 skal svaret bli 0,10 per minutt, med kvadratsum omtrent 0,54. Programmet velger i stedet den raskeste avkjølingen på gitteret. Finn ut hvorfor, og rett programmet. Kjør også med 30 rater fra 0,01 til 0,30. Svaret skal fortsatt bli 0,10.

```{.pyodide-python}
#| label: optimisation-models-debug
#| task: "Programmet prøver 20 avkjølingsrater fra 0,01 til 0,20 for kaffen i fane 4.2. Det skal beholde raten med minst kvadratsum. Som i fane 4.3 skal svaret bli 0,10 per minutt, med kvadratsum omtrent 0,54. Programmet velger i stedet den raskeste avkjølingen på gitteret. Finn ut hvorfor, og rett programmet. Kjør også med 30 rater fra 0,01 til 0,30. Svaret skal fortsatt bli 0,10. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

t = np.array([0, 5, 10, 15, 20])
maalt = np.array([80, 57, 42, 33, 28])

def kvadratsum(k):
    avvikene = 20 + 60*np.exp(-k*t) - maalt
    return sum(avvikene)

beste_rate = 0.01
for rate in np.linspace(0.01, 0.20, 20):
    if kvadratsum(rate) < kvadratsum(beste_rate):
        beste_rate = rate
print("Beste rate:", round(beste_rate, 2))
print("Kvadratsum:", round(kvadratsum(beste_rate), 2))
```
