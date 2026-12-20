I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. En enkel pol

Fullfør `ledd(A, p, t)`. Returner tidsverdien ved $t\geq 0$ som svarer til $A/(s+p)$ for $p>0$. Bruk `math.exp`.

```{py-exercise}
#| label: laplace-g-inverse-ledd
#| caption: En enkel pol
#| task: "Fullfør ledd(A, p, t). Returner tidsverdien ved $t\\geq 0$ som svarer til $A/(s+p)$ for $p>0$. Bruk math.exp."
#| show-test-hints: true
import math

def ledd(A, p, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.4060058497098381)) < 1e-8)(ledd(3, 2, 1)), "Hva er fortegnet til polen?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(ledd(2, 1, 0)), "Sjekk verdien av ledd(2, 1, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.36787944117144233)) < 1e-8)(ledd(-1, 0.5, 2)), "Sjekk verdien av ledd(-1, 0.5, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.1152031322856195)) < 1e-8)(ledd(4, 1, 0.25)), "Sjekk verdien av ledd(4, 1, 0.25)."

## RIGHT ##
import math

def ledd(A, p, t):
    return A*math.exp(-p*t)

## WRONG ##
import math

def ledd(A, p, t):
    return A*math.exp(p*t)
```

#### 2. Verdi ved start

Fullfør `start(A, B, C)`. La $y(t)=A+B e^{-t}+C e^{-3t}$. Returner verdien av $y(0)$.

```{py-exercise}
#| label: laplace-g-inverse-start
#| caption: Verdi ved start
#| task: "Fullfør start(A, B, C). La $y(t)=A+B e^{-t}+C e^{-3t}$. Returner verdien av $y(0)$."
#| show-test-hints: true
def start(A, B, C):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(start(3, -2, 1)), "Hva er eksponentialfunksjonen lik når eksponenten er null?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(start(-1, 0.5, 0)), "Startverdien kan også være negativ."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(start(2, 1, 0)), "Sjekk verdien av start(2, 1, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(start(0, 0, 3)), "Sjekk verdien av start(0, 0, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(start(-1, 0.5, 1)), "Sjekk verdien av start(-1, 0.5, 1)."

## RIGHT ##
def start(A, B, C):
    return A+B+C

## WRONG ##
def start(A, B, C):
    return A
```

#### 3. Stigning ved start

Fullfør `stigning(A, B, C)`. La $y(t)=A+B e^{-t}+C e^{-3t}$. Returner den deriverte ved $t=0$.

```{py-exercise}
#| label: laplace-g-inverse-stigning
#| caption: Stigning ved start
#| task: "Fullfør stigning(A, B, C). La $y(t)=A+B e^{-t}+C e^{-3t}$. Returner den deriverte ved $t=0$."
#| show-test-hints: true
def stigning(A, B, C):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(stigning(3, -2, 1)), "Husk kjerneregelen for det siste leddet."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-2.5)) < 1e-8)(stigning(0, 1, 0.5)), "Ta med hele bidraget fra leddet med C = 0.5."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(stigning(2, 0, -1)), "Sjekk verdien av stigning(2, 0, -1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(stigning(0, 3, 0)), "Sjekk verdien av stigning(0, 3, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(stigning(1, 0, 0)), "Sjekk verdien av stigning(1, 0, 0)."

## RIGHT ##
def stigning(A, B, C):
    return -B-3*C

## WRONG ##
def stigning(A, B, C):
    return -B-C
```

#### 4. En dobbel pol

Rett `dobbel(t)`. Koden gir tidsfunksjonen til en enkel pol. Rett den så den svarer til $1/(s+1)^2$ for $t\geq 0$.

```{py-exercise}
#| label: laplace-g-inverse-dobbel
#| caption: En dobbel pol
#| task: "Rett dobbel(t). Koden gir tidsfunksjonen til en enkel pol. Rett den så den svarer til $1/(s+1)^2$ for $t\\geq 0$."
#| show-test-hints: true
import math

def dobbel(t):
    return math.exp(-t)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(dobbel(0)), "Se på raden med en faktor t i transformtabellen."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.3032653298563167)) < 1e-8)(dobbel(0.5)), "Sjekk verdien av dobbel(0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.36787944117144233)) < 1e-8)(dobbel(1)), "Sjekk verdien av dobbel(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2706705664732254)) < 1e-8)(dobbel(2)), "Sjekk verdien av dobbel(2)."

## RIGHT ##
import math

def dobbel(t):
    return t*math.exp(-t)

## WRONG ##
import math

def dobbel(t):
    return math.exp(-t)
```

#### 5. En trippel pol

Rett `trippel(t)`. Koden skal gi tidsfunksjonen til $1/(s+1)^3$ for $t\geq 0$. En konstant faktor mangler.

```{py-exercise}
#| label: laplace-g-inverse-trippel
#| caption: En trippel pol
#| task: "Rett trippel(t). Koden skal gi tidsfunksjonen til $1/(s+1)^3$ for $t\\geq 0$. En konstant faktor mangler."
#| show-test-hints: true
import math

def trippel(t):
    return t**2*math.exp(-t)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.18393972058572117)) < 1e-8)(trippel(1)), "Hvilket fakultet hører til andre potens av t?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2706705664732254)) < 1e-8)(trippel(2)), "Sjekk verdien av trippel(2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(trippel(0)), "Sjekk verdien av trippel(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.024337524470981402)) < 1e-8)(trippel(0.25)), "Sjekk verdien av trippel(0.25)."

## RIGHT ##
import math

def trippel(t):
    return t**2*math.exp(-t)/2

## WRONG ##
import math

def trippel(t):
    return t**2*math.exp(-t)
```

### 6. Feilsøking – En løsning som starter feil {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet spalter $Y(s)=(2s^2+7s+9)/(s(s+1)(s+3))$ fra fane 3.2 i delbrøker. Det finner én koeffisient om gangen, slik som i tabellen der. Løsningen skal starte i $y(0)=2$ med stigning $y'(0)=-1$ og nærme seg 3 etter lang tid. Sluttverdien stemmer, men starten gjør det ikke. Finn ut hvorfor bare den første koeffisienten blir riktig. Kjør også med 9 som teller. Det svarer til samme ligning med begge startverdiene lik null. Da skal utskriften vise $y(0)=0$ og $y'(0)=0$.

```{pyodide-python}
#| label: debug-laplace-g-inverse
#| task: "Programmet spalter Y(s)=(2s^2+7s+9)/(s(s+1)(s+3)) fra fane 3.2 i delbrøker. Det finner én koeffisient om gangen, slik som i tabellen der. Løsningen skal starte i y(0)=2 med stigning y'(0)=-1 og nærme seg 3 etter lang tid. Sluttverdien stemmer, men starten gjør det ikke. Finn ut hvorfor bare den første koeffisienten blir riktig. Kjør også med 9 som teller. Det svarer til samme ligning med begge startverdiene lik null. Da skal utskriften vise y(0)=0 og y'(0)=0. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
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
