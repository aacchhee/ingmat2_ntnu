### Taylorpolynomer og feil

I [Regn for hånd](#by-hand) fant du anslag i ett punkt om gangen. Med en funksjon i Python kan du prøve mange steg og undersøke hvordan feilen endrer seg.

**Bruk vanlig Python uten SymPy.** Regn først ut ett eksempel for hånd. Skriv så beregningen i Python. Hver oppgave virker for seg selv. **Sjekk** prøver koden din med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Lineær tilnærming til kvadratroten

En kvadratisk plate har areal $1$ m². Vi endrer arealet med $h$ m². Bruk [tangenten fra fane 4.1](#tangent-line) til å anslå den nye sidelengden i meter. For $f(x)=\sqrt{x}$ er $f(1)=1$ og $f'(1)=1/2$. Da får vi

$$
\sqrt{1+h}\approx f(1)+f'(1)h.
$$

Fullfør `lineaer(h)` slik at den returnerer dette anslaget som et tall. Anta at $1+h>0$. Steget $h$ kan være negativt. Hvordan tror du anslaget endrer seg når du bytter fra `lineaer(0.1)` til `lineaer(-0.1)`?

```{.py-exercise}
#| label: felles-taylor-sqrt-tangent-estimate
#| caption: Lineær tilnærming til kvadratroten
#| task: Bruk vanlig Python uten SymPy. Arealet til en kvadratisk plate endres fra 1 til 1+h kvadratmeter. Anslå sidelengden i meter med tangenten. For f(x)=sqrt(x) er f(1)=1 og f'(1)=1/2. Når vi går h bort fra utviklingspunktet x0=1, gir tangentlinjen anslaget sqrt(1+h) ≈ f(1) + f'(1)*h. Fullfør lineaer(h) slik at den returnerer dette anslaget som et tall. Anta at 1+h>0. Tallet h kan være negativt.
def lineaer(h):
    # Regn ut anslaget fra tangentlinjen og returner det.
    pass

## TESTS ##
check(lineaer(0.1), 1.05, "Tangentlinjen gir f(1) + f'(1)·h med f(1) = 1 og f'(1) = 1/2. lineaer(0.1) skal gi 1.05.")
check(lineaer(0), 1, 'Ved h = 0 er du i utviklingspunktet. Da skal svaret være f(1) = 1.')
check(lineaer(-0.37), 0.815, 'h kan være negativ. lineaer(-0.37) skal gi 0.815.')
check(lineaer(0.123), 1.0615, 'lineaer(0.123) skal gi 1.0615. Ikke rund av svaret inne i funksjonen.')

## RIGHT ##
def lineaer(h):
    return 1 + h/2

## WRONG ##
def lineaer(h):
    return 1 + h
```

#### 2. Feilen i andregradstilnærmingen

Nå skal vi måle feilen i flere punkter samtidig. Vi bruker $e^x$ siden vi lett kan regne ut både funksjonsverdien og anslaget. For $f(x)=e^x$ er $f(0)=f'(0)=f''(0)=1$. Formelen fra [fane 4.1](#second-order) gir

$$
P_2(x)=f(0)+f'(0)x+\frac{f''(0)}2x^2.
$$

Fullfør `andre_feil(a, n)`. Anta at $a>0$ og at `n` er et heltall med $n\ge2$.

1. Lag `n` punkter `x` fra $-a$ til $a$ med `np.linspace(-a, a, n)`.
2. Regn ut polynomet i alle punktene. Husk at $x^2$ skrives `x**2`.
3. Bruk `np.exp` og `abs` til å finne $\lvert e^x-P_2(x)\rvert$. Returner en NumPy-array med én feil for hvert punkt.

Med `andre_feil(1, 3)` bruker du punktene $-1$, $0$ og $1$. I hvilket punkt venter du minst feil? Hvorfor?

```{.py-exercise}
#| label: felles-taylor-exp-quadratic-error
#| caption: Feilen i andregradstilnærmingen
#| task: Bruk vanlig Python uten SymPy. Vi vil se hvor godt Taylorpolynomet av orden 2 treffer e^x nær x0=0. Derfor regner vi ut feilen i mange punkter på én gang med NumPy, slik vi regnet ut den absolutte feilen i fane 4.3. For f(x)=e^x er f(0)=f'(0)=f''(0)=1. Formelen fra fane 4.1 gir P_2(x) = f(0) + f'(0)*x + f''(0)/2*x^2. Fullfør andre_feil(a, n). Lag n punkter x fra -a til a med np.linspace(-a, a, n). Returner en NumPy-array med den absolutte feilen |e^x - P_2(x)| i hvert punkt. Bruk np.exp og abs. Anta at a>0 og at n er et heltall med n≥2.
import numpy as np

def andre_feil(a, n):
    # Lag n punkter fra -a til a.
    # Regn ut den absolutte feilen i hvert punkt.
    # Returner feilene.
    pass

## TESTS ##
check(andre_feil(1, 3), [0.13212055882855767, 0, 0.2182818284590451], 'Husk faktoren 1/2 foran x² i P_2, og bruk absoluttverdien. andre_feil(1, 3) skal gi tre feil, omtrent [0.1321, 0, 0.2183].')
all(check(isinstance(a, np.ndarray) and a.shape == (11,), True, 'Returner en endimensjonal NumPy-array med én feil for hvert av de elleve punktene.') for np in [__import__('numpy')] for a in [andre_feil(0.5, 11)])
check(andre_feil(0.5, 5), [0.018469340287366576, 0.0024492169285951215, 0, 0.0027754166877413944, 0.023721270700128194], 'andre_feil(0.5, 5) skal gi omtrent [0.01847, 0.00245, 0, 0.00278, 0.02372]. Ikke rund av feilene.')
check(andre_feil(2, 5), [0.8646647167633873, 0.13212055882855767, 0, 0.2182818284590451, 2.3890560989306504], 'andre_feil(2, 5) skal gi omtrent [0.8647, 0.1321, 0, 0.2183, 2.3891]. Punktene går fra -a til a.')

## RIGHT ##
import numpy as np

def andre_feil(a, n):
    x = np.linspace(-a, a, n)
    p2 = 1 + x + x**2/2
    return abs(np.exp(x) - p2)

## WRONG ##
import numpy as np

def andre_feil(a, n):
    x = np.linspace(-a, a, n)
    p2 = 1 + x + x**2
    return abs(np.exp(x) - p2)
```

#### 3. Feilgrense for tangentlinjen

For å regne ut den faktiske feilen måtte vi kjenne funksjonsverdien. Gå tilbake til platen. Hvor mye kan tangentens anslag for $\sqrt{1+h}$ bomme når arealet endres fra $1$ til $1+h$ kvadratmeter? For $f(t)=\sqrt{t}$ er $f''(t)=-t^{-3/2}/4$. I [fane 4.2](#error-bounds) fant vi

$$
\lvert R_2(1+h)\rvert\le\frac{h^2}{2!}M,
$$

der $M$ er den største verdien av $\lvert f''(t)\rvert$ mellom $1$ og $1+h$. Siden $\lvert f''(t)\rvert$ avtar når $t$ øker, får vi med maksimum når vi tar med begge endepunktene. For andre funksjoner kan vi gå glipp av en topp mellom punktene.

Fullfør `feilgrense(h)`. Anta at $1+h>0$. Steget $h$ kan være negativt.

1. Lag 101 punkter fra 1 til $1+h$ med `np.linspace(1, 1 + h, 101)`.
2. Bruk `abs` til å finne $\lvert f''(t)\rvert$ i alle punktene. Velg den største verdien med `np.max`.
3. Returner feilgrensen i meter som et tall.

Hvorfor kan feilgrensene for `h = 0.1` og `h = -0.1` være ulike selv om stegene er like lange?

```{.py-exercise}
#| label: felles-taylor-error-bound
#| caption: Feilgrense for tangentlinjen
#| task: Bruk vanlig Python uten SymPy. Vi vil finne en øvre grense for feilen i tangentens anslag for sidelengden i meter når arealet til en kvadratisk plate endres fra 1 til 1+h kvadratmeter. Feilen er restleddet R_2(1+h) = sqrt(1+h) - (1+h/2). Taylors teorem i fane 4.2 gir en grense for den uten at vi kjenner sqrt(1+h). For f(t)=sqrt(t) er f''(t) = -(1/4)*t^(-3/2), og |R_2(1+h)| ≤ h^2/2! * M, der M er den største verdien av |f''(t)| for t mellom 1 og 1+h. Fullfør feilgrense(h) slik at den returnerer feilgrensen som et tall. Her avtar |f''(t)| for t > 0. Dermed får vi med maksimum når vi tar med begge endepunktene. Finn M med NumPy. Lag 101 punkter t fra 1 til 1+h med np.linspace(1, 1 + h, 101). Regn ut |f''(t)| i alle punktene med abs, og ta den største verdien med np.max. Anta at 1+h>0. Tallet h kan være negativt.
import numpy as np

def feilgrense(h):
    # Lag punkter t fra 1 til 1 + h.
    # Finn den største verdien av |f''(t)| i punktene.
    # Returner feilgrensen.
    pass

## TESTS ##
check(feilgrense(0.1), 0.00125, "Feilgrensen er h²/2 ganget med den største verdien av |f''(t)| for t mellom 1 og 1 + h. feilgrense(0.1) skal gi 0.00125.")
check(feilgrense(-0.19), 0.006189986282578874, "h kan være negativ. Da ligger t mellom 1 + h og 1, og |f''(t)| er størst i t = 1 + h. feilgrense(-0.19) skal gi omtrent 0.00619.")
check(feilgrense(0.5), 0.03125)
check(feilgrense(-0.36), 0.031640625)
all((check(isinstance(g, __import__('numbers').Real) and (not isinstance(g, bool)) and (g >= abs(__import__('math').sqrt(1 + h) - (1 + h / 2))), True, "Feilgrensen skal være minst like stor som den faktiske feilen |√(1 + h) − (1 + h/2)|. Det svikter for h = -0.5 eller h = 0.6. Ta den største verdien av |f''(t)| over hele intervallet.") for h in (-0.5, 0.6) for g in [feilgrense(h)]))

## RIGHT ##
import numpy as np

def feilgrense(h):
    t = np.linspace(1, 1 + h, 101)
    M = np.max(abs(-t**(-1.5)/4))
    return h**2/2 * M

## WRONG ##
import numpy as np

def feilgrense(h):
    t = np.linspace(1, 1 + h, 101)
    M = np.max(-t**(-1.5)/4)
    return h**2/2 * M
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Anslag med tangentplanet

I [fane 4.3](#tangent-plane) fant vi et anslag ved å legge til ett bidrag fra hver koordinatretning. Vi starter med funksjonsverdien `verdi`. Listene `gradient` og `steg` er like lange. Vi ganger hvert stigningstall med steget i samme retning.

Regn ut anslaget for `tangentplan(4, [2, -3], [0.5, 1])` for hånd.

Følg så løkken i startkoden når `i` er 0 og når `i` er 1. Hvilket stigningstall brukes i andre runde? Rett programmet slik at `tangentplan(verdi, gradient, steg)` returnerer anslaget som et tall for lister av alle lengder.

```{.py-exercise}
#| label: felles-taylor-tangent-plane-estimate
#| caption: Anslag med tangentplanet
#| task: Bruk vanlig Python uten SymPy. Funksjonen tangentplan(verdi, gradient, steg) får startverdien og to like lange lister med stigningstall og steg. Den skal returnere verdien i tangentplanet som et tall. Legg skalarproduktet av gradient og steg til startverdien. Startkoden gir et feil anslag for tangentplan(4, [2, -3], [0.5, 1]). Følg løkken for hånd. Rett programmet slik at det virker for lister av alle lengder.
def tangentplan(verdi, gradient, steg):
    anslag = verdi
    for i in range(len(steg)):
        anslag = anslag + gradient[0]*steg[i]
    return anslag

## TESTS ##
check(tangentplan(4, [2, -3], [0.5, 1]), 2, 'tangentplan(4, [2, -3], [0.5, 1]) skal gi 2.')
check(tangentplan(2, [-1, -0.5], [0.123, 0.0456]), 1.8542, 'tangentplan(2, [-1, -0.5], [0.123, 0.0456]) skal gi 1.8542. Det er tangentplanet til halvkulen i fane 4.3 ved punktet (2, 1).')
check(tangentplan(1, [3, -2, 0.5], [0.1, 0.2, 0.4]), 1.1, 'Funksjonen skal virke for alle lengder. tangentplan(1, [3, -2, 0.5], [0.1, 0.2, 0.4]) skal gi 1.1.')
check([tangentplan(4, [2, -3], [0, 0]), tangentplan(1, [0.5], [0.123])], [4, 1.0615], 'Uten forflytning skal anslaget være verdi, og med én variabel får du tangentlinjen. tangentplan(4, [2, -3], [0, 0]) skal gi 4, og tangentplan(1, [0.5], [0.123]) skal gi 1.0615.')

## RIGHT ##
def tangentplan(verdi, gradient, steg):
    anslag = verdi
    for i in range(len(steg)):
        anslag = anslag + gradient[i]*steg[i]
    return anslag

## WRONG ##
def tangentplan(verdi, gradient, steg):
    anslag = verdi
    for i in range(len(steg)):
        anslag = verdi + gradient[i]*steg[i]
    return anslag
```

#### 5. Taylorpolynomet til sinus

Da vi fant høyden i tangentplanet, la løkken til ett bidrag fra hver retning. Nå skal den summere leddene i [Taylorpolynomet til sinus](#sine-accuracy) rundt $x_0=0$. Bare de odde potensene er med. Med `k` ledd får vi

$$
P_{2k}(x)=\sum_{j=0}^{k-1}(-1)^j\frac{x^{2j+1}}{(2j+1)!}.
$$

Funksjonen `sinus_taylor(x, k)` skal returnere $P_{2k}(x)$ som et tall. Vinkelen `x` er i radianer. Prøv små positive heltall for `k`. Fakultetene i nevnerne vokser fort.

Startkoden legger sammen `k` ledd, men bruker feil potenser. Regn ut hva `sinus_taylor(1, 2)` skal gi, og sammenlign med det programmet regner ut.

Skriv ned eksponenten i formelen for `j` lik 0, 1 og 2. Hvilke tall får du i startkoden? Sammenlign også nevnerne. Rett beregningen av `ledd`. Husk at `math.factorial(m)` gir $m!$. Kontroller `sinus_taylor(1, 4)` mot anslaget i [fane 4.2](#sine-accuracy).

```{.py-exercise}
#| label: felles-taylor-sine-polynomial
#| caption: Taylorpolynomet til sinus
#| task: Bruk vanlig Python uten SymPy. Funksjonen sinus_taylor(x, k) skal returnere Taylorpolynomet til sinus rundt null som et tall. Vinkelen x er i radianer og k er et lite positivt heltall. Summer (-1)^j * x^(2j+1)/(2j+1)! for j fra 0 til k-1. Startkoden bruker feil potenser. Sammenlign potensene og nevnerne i formelen og koden for j lik 0, 1 og 2. Rett beregningen av ledd. math.factorial(m) gir m!.
import math

def sinus_taylor(x, k):
    summen = 0
    for j in range(k):
        ledd = (-1)**j * x**j / math.factorial(j)
        summen = summen + ledd
    return summen

## TESTS ##
check(sinus_taylor(1, 2), 0.8333333333333334, 'sinus_taylor(1, 2) skal gi 1 − 1/6 ≈ 0.8333.')
check(sinus_taylor(1, 4), 0.841468253968254, 'sinus_taylor(1, 4) skal gi 0.8414682540, som P_8(1) i fane 4.2.')
check(sinus_taylor(0.5, 1), 0.5, 'Med k = 1 er bare leddet x med, så sinus_taylor(0.5, 1) skal gi 0.5.')
check(sinus_taylor(-2, 3), -0.9333333333333333, 'x kan være negativ. sinus_taylor(-2, 3) skal gi −2 + 8/6 − 32/120 ≈ −0.9333.')
all((check(s, __import__('math').sin(x), 'Feilen |sinus_taylor(x, k) − sin(x)| skal være høyst |x|^(2k+1)/(2k+1)!, feilgrensen fra fane 4.2. Det svikter for minst ett av parene (x, k) = (1, 3), (2, 6), (-3, 5) og (0.7, 2).', tol=abs(x) ** (2 * k + 1) / __import__('math').factorial(2 * k + 1)) for x, k, s in [(x, k, sinus_taylor(x, k)) for x, k in ((1, 3), (2, 6), (-3, 5), (0.7, 2))]))

## RIGHT ##
import math

def sinus_taylor(x, k):
    summen = 0
    for j in range(k):
        ledd = (-1)**j * x**(2*j + 1) / math.factorial(2*j + 1)
        summen = summen + ledd
    return summen

## WRONG ##
import math

def sinus_taylor(x, k):
    summen = 0
    for j in range(k):
        ledd = (-1)**j * x**(2*j + 1) / math.factorial(j)
        summen = summen + ledd
    return summen
```

### Feilsøking uten poeng

For sinus utviklet vi polynomet rundt null. Nå skal vi undersøke et program som bruker et annet utviklingspunkt. Programmet skal anslå $\ln x$ med et Taylorpolynom av andre orden rundt $x_0=1$. I startpunktet skal polynomet gi $\ln(1)=0$, men programmet gir $0{,}5$. Det gir også positive svar på begge sider av 1.

Finn feilen og rett programmet. Kontroller at anslaget er null i startpunktet, positivt ved $1{,}1$ og negativt ved $0{,}9$. Forklar hvorfor disse tre kontrollene er nyttige.

```{.pyodide-python}
#| label: felles-taylor-log-step-debug
#| task: "Programmet skal anslå ln(x) med Taylorpolynomet av andre orden rundt x0 = 1. Det gir 0,5 i startpunktet og positive svar på begge sider av 1. Finn feilen og test fortegnene. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: python-debugging
# Feilsøking. Anslaget ved x = 1 skulle vært null.
def log_anslag(x):
    h = x
    return h - h**2/2

for x in [1.0, 1.1, 0.9]:
    print(x, round(log_anslag(x), 4))
```
