I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Fra pådrag til respons

Fullfør `utgang(H, F)`. Du får reelle verdier av overføringsfunksjonen og det transformerte pådraget ved samme $s$. Returner $Y(s)$ for null startverdier.

```{py-exercise}
#| label: laplace-g-response-utgang
#| caption: Fra pådrag til respons
#| task: "Fullfør utgang(H, F). Du får reelle verdier av overføringsfunksjonen og det transformerte pådraget ved samme $s$. Returner $Y(s)$ for null startverdier."
#| show-test-hints: true
def utgang(H, F):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(utgang(0.5, 6)), "Se på sammenhengen mellom Y, H og F."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(utgang(1, 0)), "Sjekk verdien av utgang(1, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-6)) < 1e-8)(utgang(-2, 3)), "Sjekk verdien av utgang(-2, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.08000000000000002)) < 1e-8)(utgang(0.2, 0.4)), "Sjekk verdien av utgang(0.2, 0.4)."

## RIGHT ##
def utgang(H, F):
    return H*F

## WRONG ##
def utgang(H, F):
    return H+F
```

#### 2. To reelle poler

Fullfør `system(s)`. Returner verdien av $H(s)=1/((s+1)(s+2))$ for $s\geq 0$.

```{py-exercise}
#| label: laplace-g-response-system
#| caption: To reelle poler
#| task: "Fullfør system(s). Returner verdien av $H(s)=1/((s+1)(s+2))$ for $s\\geq 0$."
#| show-test-hints: true
def system(s):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(system(0)), "Pass på hva som havner i nevneren."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.16666666666666666)) < 1e-8)(system(1)), "Sjekk verdien av system(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.08333333333333333)) < 1e-8)(system(2)), "Sjekk verdien av system(2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.26666666666666666)) < 1e-8)(system(0.5)), "Sjekk verdien av system(0.5)."

## RIGHT ##
def system(s):
    return 1 / ((s+1)*(s+2))

## WRONG ##
def system(s):
    return 1 / (s+1) * (s+2)
```

#### 3. Amplitude etter lang tid

Fullfør `amplitude(A, K)`. Pådraget har amplitude $A$ og systemet har forsterkning $K$ ved den aktuelle frekvensen. Returner amplituden til den varige svingningen. Begge tall er positive.

```{py-exercise}
#| label: laplace-g-response-amplitude
#| caption: Amplitude etter lang tid
#| task: "Fullfør amplitude(A, K). Pådraget har amplitude $A$ og systemet har forsterkning $K$ ved den aktuelle frekvensen. Returner amplituden til den varige svingningen. Begge tall er positive."
#| show-test-hints: true
def amplitude(A, K):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(amplitude(20, 0.25)), "Vil en forsterkning under én øke eller dempe utslaget?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(amplitude(1, 2)), "Sjekk verdien av amplitude(1, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(amplitude(3, 1)), "Sjekk verdien av amplitude(3, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.1)) < 1e-8)(amplitude(0.5, 0.2)), "Sjekk verdien av amplitude(0.5, 0.2)."

## RIGHT ##
def amplitude(A, K):
    return A*K

## WRONG ##
def amplitude(A, K):
    return A/K
```

#### 4. Impulsrespons

Rett `stot(t)`. Et fortegn er feil. Rett koden slik at den gir impulsresponsen til $H(s)=1/((s+1)(s+2))$ for $t\geq 0$.

```{py-exercise}
#| label: laplace-g-response-stot
#| caption: Impulsrespons
#| task: "Rett stot(t). Et fortegn er feil. Rett koden slik at den gir impulsresponsen til $H(s)=1/((s+1)(s+2))$ for $t\\geq 0$."
#| show-test-hints: true
import math

def stot(t):
    return math.exp(-t)+math.exp(-2*t)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(stot(0)), "Start med å undersøke responsen ved tid null."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.23254415793482963)) < 1e-8)(stot(1)), "Sjekk verdien av stot(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.11701964434787852)) < 1e-8)(stot(2)), "Sjekk verdien av stot(2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.1920065845876915)) < 1e-8)(stot(0.3)), "Sjekk verdien av stot(0.3)."

## RIGHT ##
import math

def stot(t):
    return math.exp(-t)-math.exp(-2*t)

## WRONG ##
import math

def stot(t):
    return math.exp(-t)+math.exp(-2*t)
```

#### 5. Varig svingning

Rett `varig(t)`. Koden gir hele responsen på $20\sin(2t)$ i fane 5.3. Endre den slik at den bare returnerer den stasjonære delen ved $t\geq 0$.

```{py-exercise}
#| label: laplace-g-response-varig
#| caption: Varig svingning
#| task: "Rett varig(t). Koden gir hele responsen på $20\\sin(2t)$ i fane 5.3. Endre den slik at den bare returnerer den stasjonære delen ved $t\\geq 0$."
#| show-test-hints: true
import math

def varig(t):
    return 8*math.exp(-t)-5*math.exp(-2*t)-3*math.cos(2*t)-math.sin(2*t)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-3.0)) < 1e-8)(varig(0)), "Hvilke ledd går mot null når tiden øker?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.33914308281574557)) < 1e-8)(varig(1)), "Sjekk verdien av varig(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-2.4623779024123156)) < 1e-8)(varig(0.5)), "Sjekk verdien av varig(0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-2.601095361752172)) < 1e-8)(varig(3)), "Sjekk verdien av varig(3)."

## RIGHT ##
import math

def varig(t):
    return -3*math.cos(2*t)-math.sin(2*t)

## WRONG ##
import math

def varig(t):
    return 8*math.exp(-t)-5*math.exp(-2*t)-3*math.cos(2*t)-math.sin(2*t)
```
