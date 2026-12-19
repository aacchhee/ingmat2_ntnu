I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Temperatur på et sted

Fullfør `temperatur(x, t)`. Returner temperaturen fra modellen $u(x,t)=20+x^2+2t$ ved stedet $x$ og tiden $t$. Bruk `**` for potens.

```{py-exercise}
#| label: pde-g24-readings-temperatur
#| caption: Temperatur på et sted
#| task: "Fullfør temperatur(x, t). Returner temperaturen fra modellen $u(x,t)=20+x^2+2t$ ved stedet $x$ og tiden $t$. Bruk ** for potens."
#| show-test-hints: true
def temperatur(x, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (24)) < 1e-8)(temperatur(2, 0)), "Hvilken av variablene skal stå i andre potens?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (22)) < 1e-8)(temperatur(0, 1)), "Sjekk verdien av temperatur(0, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (25)) < 1e-8)(temperatur(1, 2)), "Sjekk verdien av temperatur(1, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (26.25)) < 1e-8)(temperatur(0.5, 3)), "Sjekk verdien av temperatur(0.5, 3)."

## RIGHT ##
def temperatur(x, t):
    return 20+x**2+2*t

## WRONG ##
def temperatur(x, t):
    return 20+x+2*t
```

#### 2. Endring på ett sekund

Fullfør `endring(forste, siste)`. Du leser av samme termometer to ganger med ett sekunds mellomrom. Returner siste temperatur minus første temperatur.

```{py-exercise}
#| label: pde-g24-readings-endring
#| caption: Endring på ett sekund
#| task: "Fullfør endring(forste, siste). Du leser av samme termometer to ganger med ett sekunds mellomrom. Returner siste temperatur minus første temperatur."
#| show-test-hints: true
def endring(forste, siste):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(endring(30, 35)), "En økning skal gi et positivt tall."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-2)) < 1e-8)(endring(22, 20)), "Sjekk verdien av endring(22, 20)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(endring(20, 20)), "Sjekk verdien av endring(20, 20)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.5)) < 1e-8)(endring(20, 22.5)), "Sjekk verdien av endring(20, 22.5)."

## RIGHT ##
def endring(forste, siste):
    return siste-forste

## WRONG ##
def endring(forste, siste):
    return forste-siste
```

#### 3. Starttemperaturen

Fullfør `start(x)`. Ved tiden $t=0$ er temperaturen $20+x^2$. Returner starttemperaturen ved stedet $x$.

```{py-exercise}
#| label: pde-g24-readings-start
#| caption: Starttemperaturen
#| task: "Fullfør start(x). Ved tiden $t=0$ er temperaturen $20+x^2$. Returner starttemperaturen ved stedet $x$."
#| show-test-hints: true
def start(x):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (24)) < 1e-8)(start(2)), "Starttemperaturen ved 2 cm er fire grader over 20."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (20)) < 1e-8)(start(0)), "Sjekk verdien av start(0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (21)) < 1e-8)(start(1)), "Sjekk verdien av start(1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (32.25)) < 1e-8)(start(3.5)), "Sjekk verdien av start(3.5)."

## RIGHT ##
def start(x):
    return 20+x**2

## WRONG ##
def start(x):
    return 20+x
```

#### 4. Riktig termometer

Rett `les(x, t)`. Listen har en rad per sekund og en kolonne per centimeter. Begge starter ved 0. Koden blander rad og kolonne. Returner temperaturen ved stedet $x$ og tiden $t$, begge heltall fra 0 til 2.

```{py-exercise}
#| label: pde-g24-readings-les
#| caption: Riktig termometer
#| task: "Rett les(x, t). Listen har en rad per sekund og en kolonne per centimeter. Begge starter ved 0. Koden blander rad og kolonne. Returner temperaturen ved stedet $x$ og tiden $t$, begge heltall fra 0 til 2."
#| show-test-hints: true
def les(x, t):
    maaling = [[60, 20, 20], [60, 30, 20], [60, 35, 22.5]]
    return maaling[x][t]

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (35)) < 1e-8)(les(1, 2)), "Den første indeksen i listen velger en hel rad."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (20)) < 1e-8)(les(2, 1)), "Sjekk verdien av les(2, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (60)) < 1e-8)(les(0, 1)), "Sjekk verdien av les(0, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (22.5)) < 1e-8)(les(2, 2)), "Sjekk verdien av les(2, 2)."

## RIGHT ##
def les(x, t):
    maaling = [[60, 20, 20], [60, 30, 20], [60, 35, 22.5]]
    return maaling[t][x]

## WRONG ##
def les(x, t):
    maaling = [[60, 20, 20], [60, 30, 20], [60, 35, 22.5]]
    return maaling[x][t]
```

#### 5. Sjekk varmeligningen

Rett `rest(ut, uxx, kappa)`. Du får verdiene av $u_t$, $u_{xx}$ og temperaturledningstallet $\kappa$ i cm²/s. Returner venstre side minus høyre side i $u_t=\kappa u_{xx}$. Koden har feil fortegn.

```{py-exercise}
#| label: pde-g24-readings-rest
#| caption: Sjekk varmeligningen
#| task: "Rett rest(ut, uxx, kappa). Du får verdiene av $u_t$, $u_{xx}$ og temperaturledningstallet κ i cm²/s. Returner venstre side minus høyre side i uₜ=κ uₓₓ. Koden har feil fortegn."
#| show-test-hints: true
def rest(ut, uxx, kappa):
    return ut+kappa*uxx

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(rest(2, 2, 1)), "Hva blir avviket når de to sidene er like?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(rest(1, 2, 0.5)), "Sjekk verdien av rest(1, 2, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-5)) < 1e-8)(rest(-1, 2, 2)), "Sjekk verdien av rest(-1, 2, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(rest(0, 0, 1)), "Sjekk verdien av rest(0, 0, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(rest(1, 2, 0.25)), "Når venstre side er størst, skal avviket være positivt."

## RIGHT ##
def rest(ut, uxx, kappa):
    return ut-kappa*uxx

## WRONG ##
def rest(ut, uxx, kappa):
    return ut+kappa*uxx
```

### 6. Feilsøking – Et termometer som flytter seg {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi følger termometeret ved 1 cm gjennom tre målinger. Programmet skal vise 20, 30 og 35 grader i den rekkefølgen. Hver rad viser alle stedene ved ett tidspunkt. Finn feilen og kontroller også termometeret ved 2 cm. Det skal først endre verdi ved siste måling.

```{pyodide-python}
#| label: debug-g24-readings
#| task: "Vi følger termometeret ved 1 cm gjennom tre målinger. Programmet skal vise 20, 30 og 35 grader i den rekkefølgen. Hver rad viser alle stedene ved ett tidspunkt. Finn feilen og kontroller også termometeret ved 2 cm. Det skal først endre verdi ved siste måling. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
maaling = [[60, 20, 20, 20, 20],
           [60, 30, 20, 20, 20],
           [60, 35, 22.5, 20, 20]]
sted = 1
for tid in [0, 1, 2]:
    print(tid, maaling[sted][tid])
```
