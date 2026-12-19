I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Odde utvidelse

Fullfør `odde(x)`. På $[0,1]$ er funksjonen $x^2$. Returner verdien av den odde utvidelsen for $-1<x<1$. Du kan bruke `abs(x)` eller `if`.

```{py-exercise}
#| label: fourier-modes-odde
#| caption: Odde utvidelse
#| task: "Fullfør odde(x). På $[0,1]$ er funksjonen $x^2$. Returner verdien av den odde utvidelsen for $-1<x<1$. Du kan bruke abs(x) eller if."
#| show-test-hints: true
def odde(x):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.25)) < 1e-8)(odde(-0.5)), "Sammenlign verdiene ved motsatte argumenter."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(odde(0.5)), "Sjekk verdien av odde(0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(odde(0)), "Sjekk verdien av odde(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.5625)) < 1e-8)(odde(-0.75)), "Sjekk verdien av odde(-0.75)."

## RIGHT ##
def odde(x):
    return x*abs(x)

## WRONG ##
def odde(x):
    return x**2
```

#### 2. Fra lengde til bølge

Fullfør `bolgetall(n, a)`. Du lager en sinusrekke på intervallet fra 0 til `a`. Returner tallet $k_n$ som står foran $x$ i $\sin(k_n x)$. Bruk `math.pi`. Her er $a>0$ og $n\ge1$.

```{py-exercise}
#| label: fourier-modes-bolgetall
#| caption: Fra lengde til bølge
#| task: "Fullfør bolgetall(n, a). Du lager en sinusrekke på intervallet fra 0 til a. Returner tallet $k_n$ som står foran $x$ i $\\sin(k_n x)$. Bruk math.pi. Her er $a>0$ og $n\\ge1$."
#| show-test-hints: true
import math

def bolgetall(n, a):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.141592653589793)) < 1e-8)(bolgetall(1, 1)), "Hele den speilede perioden er dobbelt så lang som intervallet."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.0943951023931953)) < 1e-8)(bolgetall(2, 3)), "Sjekk verdien av bolgetall(2, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (25.132741228718345)) < 1e-8)(bolgetall(4, 0.5)), "Sjekk verdien av bolgetall(4, 0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4.71238898038469)) < 1e-8)(bolgetall(3, 2)), "Sjekk verdien av bolgetall(3, 2)."

## RIGHT ##
import math

def bolgetall(n, a):
    return n*math.pi/a

## WRONG ##
import math

def bolgetall(n, a):
    return 2*n*math.pi/a
```

#### 3. Tid på strengen

Fullfør `svingning(n, t)`. Strengen slippes uten startfart ved tiden 0. Returner tidsfaktoren $\cos(n\pi t)$ ved tiden `t`. Bruk `math.cos` og `math.pi`.

```{py-exercise}
#| label: fourier-modes-svingning
#| caption: Tid på strengen
#| task: "Fullfør svingning(n, t). Strengen slippes uten startfart ved tiden 0. Returner tidsfaktoren $\\cos(n\\pi t)$ ved tiden t. Bruk math.cos og math.pi."
#| show-test-hints: true
import math

def svingning(n, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(svingning(1, 0)), "Ved start skal formen være uendret."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1.0)) < 1e-8)(svingning(2, 0.5)), "Sjekk verdien av svingning(2, 0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1.0)) < 1e-8)(svingning(3, 1)), "Sjekk verdien av svingning(3, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.7071067811865476)) < 1e-8)(svingning(1, 0.25)), "Sjekk verdien av svingning(1, 0.25)."

## RIGHT ##
import math

def svingning(n, t):
    return math.cos(n*math.pi*t)

## WRONG ##
import math

def svingning(n, t):
    return math.sin(n*math.pi*t)
```

#### 4. Firkantbølgen

Rett `firkant(n)`. Startkoden gir koeffisienten for odde `n` i fane 2.2. Sørg for riktig svar også for positive partall. Bruk `n % 2` for å sjekke om `n` er partall.

```{py-exercise}
#| label: fourier-modes-firkant
#| caption: Firkantbølgen
#| task: "Rett firkant(n). Startkoden gir koeffisienten for odde n i fane 2.2. Sørg for riktig svar også for positive partall. Bruk n % 2 for å sjekke om n er partall."
#| show-test-hints: true
import math

def firkant(n):
    return 4/(math.pi*n)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(firkant(2)), "Hva skjer med telleren når n er et partall?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.2732395447351628)) < 1e-8)(firkant(1)), "Sjekk verdien av firkant(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.4244131815783876)) < 1e-8)(firkant(3)), "Sjekk verdien av firkant(3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(firkant(4)), "Sjekk verdien av firkant(4)."

## RIGHT ##
import math

def firkant(n):
    return 0 if n % 2 == 0 else 4/(math.pi*n)

## WRONG ##
import math

def firkant(n):
    return 4/(math.pi*n)
```

#### 5. Varme i en stav

Rett `demping(n, t)`. Koden demper alle bølgene like raskt. Rett tidsfaktoren for ledd nummer `n` i staven i fane 2.5. Bruk `math.exp` og `math.pi`.

```{py-exercise}
#| label: fourier-modes-demping
#| caption: Varme i en stav
#| task: "Rett demping(n, t). Koden demper alle bølgene like raskt. Rett tidsfaktoren for ledd nummer n i staven i fane 2.5. Bruk math.exp og math.pi."
#| show-test-hints: true
import math

def demping(n, t):
    return math.exp(-math.pi**2*t)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.6738254512314336)) < 1e-8)(demping(2, 0.01)), "Sammenlign tidsfaktorene for første og andre ledd."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.37270783885343794)) < 1e-8)(demping(1, 0.1)), "Sjekk verdien av demping(1, 0.1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(demping(3, 0)), "Sjekk verdien av demping(3, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.04249905628536254)) < 1e-8)(demping(4, 0.02)), "Sjekk verdien av demping(4, 0.02)."

## RIGHT ##
import math

def demping(n, t):
    return math.exp(-(n*math.pi)**2*t)

## WRONG ##
import math

def demping(n, t):
    return math.exp(-math.pi**2*t)
```
