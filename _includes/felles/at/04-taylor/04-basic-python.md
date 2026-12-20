### Taylorpolynomer og feil

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Lineær tilnærming til kvadratroten

Tangentlinjen gir et raskt anslag for en kvadratrot, som i innledningen til fane 4.1. For $f(x)=\sqrt{x}$ er $f(1)=1$ og $f'(1)=1/2$. Når vi går $h$ bort fra utviklingspunktet $x_0=1$, gir tangentlinjen anslaget $\sqrt{1+h}\approx f(1)+f'(1)\cdot h$. Fullfør `lineaer(h)` slik at den returnerer dette anslaget som et tall. Anta at $1+h>0$. Tallet $h$ kan være negativt. For eksempel skal `lineaer(0.1)` gi 1,05. Det er et anslag for $\sqrt{1{,}1}\approx1{,}0488$.

```{.py-exercise}
#| label: felles-taylor-sqrt-tangent-estimate
#| caption: Lineær tilnærming til kvadratroten
#| task: Bruk vanlig Python uten SymPy. Tangentlinjen gir et raskt anslag for en kvadratrot, som i innledningen til fane 4.1. For f(x)=sqrt(x) er f(1)=1 og f'(1)=1/2. Når vi går h bort fra utviklingspunktet x0=1, gir tangentlinjen anslaget sqrt(1+h) ≈ f(1) + f'(1)*h. Fullfør lineaer(h) slik at den returnerer dette anslaget som et tall. Anta at 1+h>0. Tallet h kan være negativt. For eksempel skal lineaer(0.1) gi 1,05. Det er et anslag for sqrt(1,1) ≈ 1,0488.
def lineaer(h):
    # Regn ut anslaget fra tangentlinjen og returner det.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.05)) < 1e-8)(lineaer(0.1)), "Tangentlinjen gir f(1) + f'(1)·h med f(1) = 1 og f'(1) = 1/2. lineaer(0.1) skal gi 1.05."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(lineaer(0)), "Ved h = 0 er du i utviklingspunktet. Da skal svaret være f(1) = 1."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.815)) < 1e-8)(lineaer(-0.37)), "h kan være negativ. lineaer(-0.37) skal gi 0.815."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.0615)) < 1e-8)(lineaer(0.123)), "lineaer(0.123) skal gi 1.0615. Ikke rund av svaret inne i funksjonen."

## RIGHT ##
def lineaer(h):
    return 1 + h/2

## WRONG ##
def lineaer(h):
    return 1 + h
```
#### 2. Feilen i andregradstilnærmingen

Vi vil se hvor godt Taylorpolynomet av orden 2 treffer $e^x$ nær $x_0=0$. Derfor regner vi ut feilen i mange punkter på én gang med NumPy, slik vi regnet ut den absolutte feilen i fane 4.3. For $f(x)=e^x$ er $f(0)=f'(0)=f''(0)=1$. Formelen fra fane 4.1 gir $P_2(x)=f(0)+f'(0)\,x+\frac{f''(0)}{2}x^2$. Fullfør `andre_feil(a, n)`. Lag `n` punkter `x` fra $-a$ til $a$ med `np.linspace(-a, a, n)`. Returner en NumPy-array med den absolutte feilen $|e^x-P_2(x)|$ i hvert punkt. Bruk `np.exp` og `abs`. Anta at $a>0$ og at `n` er et helt tall med $n\ge2$. For eksempel gir `andre_feil(1, 3)` punktene $-1$, $0$ og $1$. Da skal svaret være omtrent `[0.1321, 0, 0.2183]`. Feilen er null i utviklingspunktet og vokser når vi går bort fra det.

```{.py-exercise}
#| label: felles-taylor-exp-quadratic-error
#| caption: Feilen i andregradstilnærmingen
#| task: Bruk vanlig Python uten SymPy. Vi vil se hvor godt Taylorpolynomet av orden 2 treffer e^x nær x0=0. Derfor regner vi ut feilen i mange punkter på én gang med NumPy, slik vi regnet ut den absolutte feilen i fane 4.3. For f(x)=e^x er f(0)=f'(0)=f''(0)=1. Formelen fra fane 4.1 gir P_2(x) = f(0) + f'(0)*x + f''(0)/2*x^2. Fullfør andre_feil(a, n). Lag n punkter x fra -a til a med np.linspace(-a, a, n). Returner en NumPy-array med den absolutte feilen |e^x - P_2(x)| i hvert punkt. Bruk np.exp og abs. Anta at a>0 og at n er et helt tall med n≥2. For eksempel gir andre_feil(1, 3) punktene -1, 0 og 1. Da skal svaret være omtrent [0.1321, 0, 0.2183]. Feilen er null i utviklingspunktet og vokser når vi går bort fra det.
import numpy as np

def andre_feil(a, n):
    # Lag n punkter fra -a til a.
    # Regn ut den absolutte feilen i hvert punkt.
    # Returner feilene.
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 1) and len(resultat) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(resultat, [0.13212055882855767, 0, 0.2182818284590451])))(andre_feil(1, 3)), "Husk faktoren 1/2 foran x² i P_2, og bruk absoluttverdien. andre_feil(1, 3) skal gi tre feil, omtrent [0.1321, 0, 0.2183]."
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 1) and len(resultat) == 11)(andre_feil(0.5, 11)), "andre_feil(0.5, 11) skal gi 11 tall, ett for hvert punkt fra np.linspace(-a, a, n)."
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 1) and len(resultat) == 5 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(resultat, [0.018469340287366576, 0.0024492169285951215, 0, 0.0027754166877413944, 0.023721270700128194])))(andre_feil(0.5, 5)), "andre_feil(0.5, 5) skal gi omtrent [0.01847, 0.00245, 0, 0.00278, 0.02372]. Ikke rund av feilene."
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 1) and len(resultat) == 5 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(resultat, [0.8646647167633873, 0.13212055882855767, 0, 0.2182818284590451, 2.3890560989306504])))(andre_feil(2, 5)), "andre_feil(2, 5) skal gi omtrent [0.8647, 0.1321, 0, 0.2183, 2.3891]. Punktene går fra -a til a."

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

Vi vil finne en øvre grense for feilen i anslaget fra oppgave 1. Feilen er restleddet $R_2(1+h)=\sqrt{1+h}-(1+h/2)$. Taylors teorem i fane 4.2 gir en grense for den uten at vi kjenner $\sqrt{1+h}$. For $f(t)=\sqrt{t}$ er $f''(t)=-\frac14 t^{-3/2}$, og
$$
|R_2(1+h)|\le\frac{h^2}{2!}\,M,
$$
der $M$ er den største verdien av $|f''(t)|$ for $t$ mellom 1 og $1+h$. Fullfør `feilgrense(h)` slik at den returnerer feilgrensen som et tall. Finn $M$ med NumPy. Lag 101 punkter `t` fra 1 til $1+h$ med `np.linspace(1, 1 + h, 101)`. Regn ut $|f''(t)|$ i alle punktene med `abs`, og ta den største verdien med `np.max`. Anta at $1+h>0$. Tallet $h$ kan være negativt. For eksempel skal `feilgrense(0.1)` gi $\frac{0{,}1^2}{2}\cdot\frac14=0{,}00125$. Den faktiske feilen er $|\sqrt{1{,}1}-1{,}05|\approx0{,}00119$, så grensen holder.

```{.py-exercise}
#| label: felles-taylor-error-bound
#| caption: Feilgrense for tangentlinjen
#| task: Bruk vanlig Python uten SymPy. Vi vil finne en øvre grense for feilen i anslaget fra oppgave 1. Feilen er restleddet R_2(1+h) = sqrt(1+h) - (1+h/2). Taylors teorem i fane 4.2 gir en grense for den uten at vi kjenner sqrt(1+h). For f(t)=sqrt(t) er f''(t) = -(1/4)*t^(-3/2), og |R_2(1+h)| ≤ h^2/2! * M, der M er den største verdien av |f''(t)| for t mellom 1 og 1+h. Fullfør feilgrense(h) slik at den returnerer feilgrensen som et tall. Finn M med NumPy. Lag 101 punkter t fra 1 til 1+h med np.linspace(1, 1 + h, 101). Regn ut |f''(t)| i alle punktene med abs, og ta den største verdien med np.max. Anta at 1+h>0. Tallet h kan være negativt. For eksempel skal feilgrense(0.1) gi 0,1^2/2 * 1/4 = 0,00125. Den faktiske feilen er |sqrt(1,1) - 1,05| ≈ 0,00119, så grensen holder.
import numpy as np

def feilgrense(h):
    # Lag punkter t fra 1 til 1 + h.
    # Finn den største verdien av |f''(t)| i punktene.
    # Returner feilgrensen.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.00125)) < 1e-8)(feilgrense(0.1)), "Feilgrensen er h²/2 ganget med den største verdien av |f''(t)| for t mellom 1 og 1 + h. feilgrense(0.1) skal gi 0.00125."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.006189986282578874)) < 1e-8)(feilgrense(-0.19)), "h kan være negativ. Da ligger t mellom 1 + h og 1, og |f''(t)| er størst i t = 1 + h. feilgrense(-0.19) skal gi omtrent 0.00619."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.03125)) < 1e-8)(feilgrense(0.5)), "feilgrense(0.5) skal gi 0.03125."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.031640625)) < 1e-8)(feilgrense(-0.36)), "feilgrense(-0.36) skal gi 0.031640625."
assert (lambda grenser: all(isinstance(g, __import__("numbers").Real) and not isinstance(g, bool) and g >= abs(__import__("math").sqrt(1 + h) - (1 + h/2)) for h, g in grenser))([(h, feilgrense(h)) for h in (-0.5, 0.6)]), "Feilgrensen skal være minst like stor som den faktiske feilen |√(1 + h) − (1 + h/2)|. Det svikter for h = -0.5 eller h = 0.6. Ta den største verdien av |f''(t)| over hele intervallet."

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

Tangentplanet gir et anslag for en funksjon av flere variabler, som i fane 4.3. I utviklingspunktet kjenner vi funksjonsverdien `verdi` og gradienten `gradient`. Vi flytter oss med forflytningen `steg`, som heter $\vec h$ i fane 4.3. Anslaget er $P_1=\text{verdi}+\nabla f\cdot\vec h$. Prikkproduktet har ett ledd for hver variabel, så anslaget er `verdi + gradient[0]*steg[0] + gradient[1]*steg[1] + ...`. Funksjonen `tangentplan(verdi, gradient, steg)` får `gradient` og `steg` som to like lange lister. Den skal returnere anslaget som et tall. I startkoden går `for`-løkken gjennom indeksene `i` = 0, 1, … for alle komponentene og legger til ett ledd om gangen. Men programmet gir feil svar. For eksempel gir `tangentplan(4, [2, -3], [0.5, 1])` nå 7, mens anslaget skal være $4+2\cdot0{,}5+(-3)\cdot1=2$. Regn ut leddene i løkken for hånd, og se hvilken komponent av gradienten startkoden bruker. Rett programmet slik at det virker for lister av alle lengder.

```{.py-exercise}
#| label: felles-taylor-tangent-plane-estimate
#| caption: Anslag med tangentplanet
#| task: Bruk vanlig Python uten SymPy. Tangentplanet gir et anslag for en funksjon av flere variabler, som i fane 4.3. I utviklingspunktet kjenner vi funksjonsverdien verdi og gradienten gradient. Vi flytter oss med forflytningen steg, som heter h i fane 4.3. Anslaget er P_1 = verdi + (gradienten prikket med h). Prikkproduktet har ett ledd for hver variabel, så anslaget er verdi + gradient[0]*steg[0] + gradient[1]*steg[1] + ... Funksjonen tangentplan(verdi, gradient, steg) får gradient og steg som to like lange lister. Den skal returnere anslaget som et tall. I startkoden går for-løkken gjennom indeksene i = 0, 1, ... for alle komponentene og legger til ett ledd om gangen. Men programmet gir feil svar. For eksempel gir tangentplan(4, [2, -3], [0.5, 1]) nå 7, mens anslaget skal være 4 + 2*0,5 + (-3)*1 = 2. Regn ut leddene i løkken for hånd, og se hvilken komponent av gradienten startkoden bruker. Rett programmet slik at det virker for lister av alle lengder.
def tangentplan(verdi, gradient, steg):
    anslag = verdi
    for i in range(len(steg)):
        anslag = anslag + gradient[0]*steg[i]
    return anslag

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(tangentplan(4, [2, -3], [0.5, 1])), "Hvert ledd skal bruke sin egen partiellderiverte, gradient[i] ganget med steg[i]. tangentplan(4, [2, -3], [0.5, 1]) skal gi 2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.8542)) < 1e-8)(tangentplan(2, [-1, -0.5], [0.123, 0.0456])), "tangentplan(2, [-1, -0.5], [0.123, 0.0456]) skal gi 1.8542. Det er tangentplanet til halvkulen i fane 4.3 ved punktet (2, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.1)) < 1e-8)(tangentplan(1, [3, -2, 0.5], [0.1, 0.2, 0.4])), "Funksjonen skal virke for alle lengder. tangentplan(1, [3, -2, 0.5], [0.1, 0.2, 0.4]) skal gi 1.1."
assert (lambda a, b: all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in (a, b)) and abs(a - 4) < 1e-8 and abs(b - 1.0615) < 1e-8)(tangentplan(4, [2, -3], [0, 0]), tangentplan(1, [0.5], [0.123])), "Uten forflytning skal anslaget være verdi, og med én variabel får du tangentlinjen. tangentplan(4, [2, -3], [0, 0]) skal gi 4, og tangentplan(1, [0.5], [0.123]) skal gi 1.0615."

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

Med en `for`-løkke kan Python legge sammen så mange Taylorledd vi vil. Funksjonen skal regne ut Taylorpolynomet til sinus rundt $x_0=0$, som i eksempel 3 i fane 4.2. Bare de odde potensene er med, og Taylorpolynomet med `k` ledd er
$$
P_{2k}(x)=\sum_{j=0}^{k-1}(-1)^j\frac{x^{2j+1}}{(2j+1)!}=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots.
$$
Funksjonen `sinus_taylor(x, k)` skal returnere $P_{2k}(x)$ som et tall. Startkoden går gjennom $j=0,1,\dots,k-1$ og legger til ett ledd hver gang. Men leddet har potensen $x^j$ og $j!$ i nevneren, så programmet bruker feil potenser. For eksempel gir `sinus_taylor(1, 2)` nå $1-1=0$, men svaret skal være $1-\frac{1}{3!}\approx0{,}8333$. Endre linjen som regner ut `ledd`, slik at ledd nummer $j$ blir $(-1)^j x^{2j+1}/(2j+1)!$. Husk gangetegnet og skriv `2*j + 1` i Python. `math.factorial(m)` gir $m!$. Med `sinus_taylor(1, 4)` skal du få 0,8414682540, som i fane 4.2.

```{.py-exercise}
#| label: felles-taylor-sine-polynomial
#| caption: Taylorpolynomet til sinus
#| task: Bruk vanlig Python uten SymPy. Med en for-løkke kan Python legge sammen så mange Taylorledd vi vil. Funksjonen skal regne ut Taylorpolynomet til sinus rundt x0=0, som i eksempel 3 i fane 4.2. Bare de odde potensene er med, og Taylorpolynomet med k ledd er P_2k(x) = summen for j=0, ..., k-1 av (-1)^j * x^(2j+1)/(2j+1)! = x - x^3/3! + x^5/5! - ... . Funksjonen sinus_taylor(x, k) skal returnere P_2k(x) som et tall. Startkoden går gjennom j=0, 1, ..., k-1 og legger til ett ledd hver gang. Men leddet har potensen x^j og j! i nevneren, så programmet bruker feil potenser. For eksempel gir sinus_taylor(1, 2) nå 1-1=0, men svaret skal være 1 - 1/3! ≈ 0,8333. Endre linjen som regner ut ledd, slik at ledd nummer j blir (-1)^j * x^(2j+1)/(2j+1)!. Husk gangetegnet og skriv 2*j + 1 i Python. math.factorial(m) gir m!. Med sinus_taylor(1, 4) skal du få 0,8414682540, som i fane 4.2.
import math

def sinus_taylor(x, k):
    summen = 0
    for j in range(k):
        ledd = (-1)**j * x**j / math.factorial(j)
        summen = summen + ledd
    return summen

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.8333333333333334)) < 1e-8)(sinus_taylor(1, 2)), "Ledd nummer j skal ha potensen 2*j + 1 og (2*j + 1)! i nevneren. sinus_taylor(1, 2) skal gi 1 − 1/6 ≈ 0.8333."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.841468253968254)) < 1e-8)(sinus_taylor(1, 4)), "sinus_taylor(1, 4) skal gi 0.8414682540, som P_8(1) i fane 4.2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(sinus_taylor(0.5, 1)), "Med k = 1 er bare leddet x med, så sinus_taylor(0.5, 1) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-0.9333333333333333)) < 1e-8)(sinus_taylor(-2, 3)), "x kan være negativ. sinus_taylor(-2, 3) skal gi −2 + 8/6 − 32/120 ≈ −0.9333."
assert (lambda par: all(isinstance(s, __import__("numbers").Real) and not isinstance(s, bool) and abs(s - __import__("math").sin(x)) <= abs(x)**(2*k + 1)/__import__("math").factorial(2*k + 1) for x, k, s in par))([(x, k, sinus_taylor(x, k)) for x, k in ((1, 3), (2, 6), (-3, 5), (0.7, 2))]), "Feilen |sinus_taylor(x, k) − sin(x)| skal være høyst |x|^(2k+1)/(2k+1)!, feilgrensen fra fane 4.2. Det svikter for minst ett av parene (x, k) = (1, 3), (2, 6), (-3, 5) og (0.7, 2)."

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