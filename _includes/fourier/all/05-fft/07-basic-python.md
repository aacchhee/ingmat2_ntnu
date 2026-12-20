I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Tid mellom prøver

Fullfør `avstand(rate)`. Du får antall prøver per sekund som et positivt tall. Returner antall sekunder mellom to prøver.

```{py-exercise}
#| label: fourier-fft-avstand
#| caption: Tid mellom prøver
#| task: "Fullfør avstand(rate). Du får antall prøver per sekund som et positivt tall. Returner antall sekunder mellom to prøver."
#| show-test-hints: true
def avstand(rate):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.1)) < 1e-8)(avstand(10)), "Hvor mange like lange intervaller skal få plass i ett sekund?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.000125)) < 1e-8)(avstand(8000)), "Sjekk verdien av avstand(8000)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(avstand(1)), "Sjekk verdien av avstand(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(avstand(4)), "Sjekk verdien av avstand(4)."

## RIGHT ##
def avstand(rate):
    return 1/rate

## WRONG ##
def avstand(rate):
    return rate
```

#### 2. Første tall i transformen

Fullfør `forste(prover)`. `prover` er en liste med reelle målinger. Returner DFT-verdien $F[0]$. Du kan bruke `sum`.

```{py-exercise}
#| label: fourier-fft-forste
#| caption: Første tall i transformen
#| task: "Fullfør forste(prover). prover er en liste med reelle målinger. Returner DFT-verdien $F[0]$. Du kan bruke sum."
#| show-test-hints: true
def forste(prover):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(forste([-1, 4, 2])), "Hva er vekten til hver måling når k er null?"
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-0.75)) < 1e-8)(forste([-1, 0.25])), "Summen kan være negativ. Ta også med desimalene."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(forste([2, -2])), "Sjekk verdien av forste([2, -2])."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(forste([3])), "Sjekk verdien av forste([3])."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (10)) < 1e-8)(forste([1, 2, 3, 4])), "Sjekk verdien av forste([1, 2, 3, 4])."

## RIGHT ##
def forste(prover):
    return sum(prover)

## WRONG ##
def forste(prover):
    return prover[0]
```

#### 3. Tilbake rundt ringen

Fullfør `plass(n, m, N)`. Returner heltallsindeksen til `g` i ledd nummer `m` når du beregner syklisk konvolusjon ved plass `n`. Listen har lengde `N`. Bruk `%` så svaret alltid ligger fra 0 til `N` minus 1.

```{py-exercise}
#| label: fourier-fft-plass
#| caption: Tilbake rundt ringen
#| task: "Fullfør plass(n, m, N). Returner heltallsindeksen til g i ledd nummer m når du beregner syklisk konvolusjon ved plass n. Listen har lengde N. Bruk % så svaret alltid ligger fra 0 til N minus 1."
#| show-test-hints: true
def plass(n, m, N):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 2)(plass(0, 1, 3)), "Hva er plassen rett før den første i en liste med tre tall?"
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 3)(plass(0, 2, 5)), "Gå to plasser bakover fra 0 på en ring med fem plasser. Returner et heltall."
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 3)(plass(1, 3, 5)), "Tell tre plasser bakover fra plass 1."
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 1)(plass(0, 2, 3)), "Hvor havner du to plasser bak 0 når ringen har tre plasser?"
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 3)(plass(1, 2, 4)), "Sjekk verdien av plass(1, 2, 4)."
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 2)(plass(3, 1, 4)), "Sjekk verdien av plass(3, 1, 4)."
assert (lambda v: isinstance(v, __import__('numbers').Integral) and not isinstance(v, bool) and v == 0)(plass(0, 0, 2)), "Sjekk verdien av plass(0, 0, 2)."

## RIGHT ##
def plass(n, m, N):
    return (n-m) % N

## WRONG ##
def plass(n, m, N):
    return n-m
```

#### 4. Energi fra spekteret

Rett `energi(kvadrater)`. Listen inneholder tallene $|F[k]|^2$ for alle frekvensene. Koden glemmer en faktor. Returner energien i de opprinnelige prøvene. Bruk `len(kvadrater)` for antallet.

```{py-exercise}
#| label: fourier-fft-energi
#| caption: Energi fra spekteret
#| task: "Rett energi(kvadrater). Listen inneholder tallene $|F[k]|^2$ for alle frekvensene. Koden glemmer en faktor. Returner energien i de opprinnelige prøvene. Bruk len(kvadrater) for antallet."
#| show-test-hints: true
def energi(kvadrater):
    return sum(kvadrater)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (21.0)) < 1e-8)(energi([25, 19, 19])), "Sjekk normaliseringen i energiformelen for tre prøver."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4.0)) < 1e-8)(energi([4, 4])), "Sjekk verdien av energi([4, 4])."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(energi([2])), "Sjekk verdien av energi([2])."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(energi([1, 0, 0, 0])), "Sjekk verdien av energi([1, 0, 0, 0])."

## RIGHT ##
def energi(kvadrater):
    return sum(kvadrater)/len(kvadrater)

## WRONG ##
def energi(kvadrater):
    return sum(kvadrater)
```

#### 5. Lavpass med to sider

Rett `lavpass(hz, verdi)`. Koden fjerner bare de høye positive frekvensene. Returner 0 hvis frekvensen er over 800 Hz i absoluttverdi. Ellers skal du returnere det reelle tallet `verdi` uendret.

```{py-exercise}
#| label: fourier-fft-lavpass
#| caption: Lavpass med to sider
#| task: "Rett lavpass(hz, verdi). Koden fjerner bare de høye positive frekvensene. Returner 0 hvis frekvensen er over 800 Hz i absoluttverdi. Ellers skal du returnere det reelle tallet verdi uendret."
#| show-test-hints: true
def lavpass(hz, verdi):
    return 0 if hz > 800 else verdi

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(lavpass(-1200, 2)), "Hva bør skje med toppen ved minus 1200 Hz?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(lavpass(800.5, 1)), "Sammenlign med grensen før du runder av."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1.25)) < 1e-8)(lavpass(-0.5, -1.25)), "Behold hele verdien innenfor frekvensbåndet."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(lavpass(-801, -1)), "Sjekk frekvensen like utenfor grensen på negativ side."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(lavpass(801, 1)), "Sjekk frekvensen like utenfor grensen på positiv side."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(lavpass(1200, -3)), "Sjekk verdien av lavpass(1200, -3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(lavpass(800, 2)), "Sjekk verdien av lavpass(800, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(lavpass(-800, 4)), "Sjekk verdien av lavpass(-800, 4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(lavpass(440, -1)), "Sjekk verdien av lavpass(440, -1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(lavpass(0, 3)), "Sjekk verdien av lavpass(0, 3)."

## RIGHT ##
def lavpass(hz, verdi):
    return 0 if abs(hz) > 800 else verdi

## WRONG ##
def lavpass(hz, verdi):
    return 0 if hz > 800 else verdi
```

### 6. Feilsøking – Toner som flytter seg {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bruker lyden fra fane 5.5, men tar bare opp et halvt sekund. Det gir 4000 prøver. Programmet skriver ut toppene i spekteret. De skal ligge ved pluss og minus 440 Hz med høyde 0,5 og ved pluss og minus 1200 Hz med høyde 0,25. Høydene stemmer, men frekvensene gjør det ikke. Finn feilen. Kjør også med `N = 16000`, altså to sekunder. Tonene skal ha de samme frekvensene uansett hvor lenge vi måler.

```{pyodide-python}
#| label: debug-fourier-fft
#| task: "Vi bruker lyden fra fane 5.5, men tar bare opp et halvt sekund. Det gir 4000 prøver. Programmet skriver ut toppene i spekteret. De skal ligge ved pluss og minus 440 Hz med høyde 0,5 og ved pluss og minus 1200 Hz med høyde 0,25. Høydene stemmer, men frekvensene gjør det ikke. Finn feilen. Kjør også med N = 16000, altså to sekunder. Tonene skal ha de samme frekvensene uansett hvor lenge vi måler. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

rate = 8000
N = 4000
t = np.arange(N)/rate
lyd = np.sin(2*np.pi*440*t) + 0.5*np.sin(2*np.pi*1200*t)
F = np.fft.fft(lyd)
hz = np.fft.fftfreq(N, d=1/N)
print("Måletid:", N/rate, "s")
for k in range(N):
    if abs(F[k])/N > 0.1:
        print("Topp ved", round(hz[k]), "Hz med høyde", round(abs(F[k])/N, 2))
```
