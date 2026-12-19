### Løsninger og transport

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Uavhengig av x

Funksjonen $f(x,y)=y^2$ oppfyller $f_x=0$. Fullfør `flate(x, y)` som returnerer verdien av $f$ i punktet $(x,y)$. Punkter med samme $y$ skal gi samme verdi.

```{py-exercise}
#| label: pde-1-flate
#| caption: Uavhengig av x
#| task: Funksjonen f(x,y)=y^2 oppfyller f_x=0. Fullfør flate(x, y) som returnerer verdien av f i punktet (x,y). Punkter med samme y skal gi samme verdi.
#| show-test-hints: true
def flate(x, y):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(flate(0, 3)), "Hvilken koordinat kan du endre uten at høyden endrer seg?"
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(flate(4, 3)), "Sjekk verdien av flate(4, 3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(flate(-2, -1)), "Sjekk verdien av flate(-2, -1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(flate(1, 0)), "Sjekk verdien av flate(1, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(flate(0,.5)), "flate(0,.5) skal gi 0.25."

## RIGHT ##
def flate(x, y):
    return y**2

## WRONG ##
def flate(x, y):
    return x**2
```

#### 2. Like partiellderiverte

Fullfør `sumflate(x, y)` som returnerer høyden på flaten $z=(x+y)^2$ i punktet $(x,y)$. På denne flaten er stigningen den samme i $x$- og $y$-retningen.

```{py-exercise}
#| label: pde-1-sumflate
#| caption: Like partiellderiverte
#| task: Fullfør sumflate(x, y) som returnerer høyden på flaten z=(x+y)^2 i punktet (x,y). På denne flaten er stigningen den samme i x- og y-retningen.
#| show-test-hints: true
def sumflate(x, y):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(sumflate(1, 2)), "Legg sammen før du kvadrerer."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(sumflate(-2, 2)), "Sjekk verdien av sumflate(-2, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(sumflate(-3, 1)), "Sjekk verdien av sumflate(-3, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(sumflate(0, 0.5)), "Sjekk verdien av sumflate(0, 0.5)."

## RIGHT ##
def sumflate(x, y):
    return (x+y)**2

## WRONG ##
def sumflate(x, y):
    return x**2+y**2
```

#### 3. Hvor startet signalet?

Ligningen $u_t=c u_x$ har løsningen $u(x,t)=g(x+ct)$. Fullfør `startpunkt(x, t, c)`. Returner posisjonen ved tiden 0 som signalet i posisjon $x$ ved tiden $t$ kommer fra. Når $c>0$, går signalet mot venstre. Returner bare posisjonen, uten å kalle $g$.

```{py-exercise}
#| label: pde-1-startpunkt
#| caption: Hvor startet signalet?
#| task: Ligningen u_t=c u_x har løsningen u(x,t)=g(x+ct). Fullfør startpunkt(x, t, c). Returner posisjonen ved tiden 0 som signalet i posisjon x ved tiden t kommer fra. Når c>0, går signalet mot venstre. Returner bare posisjonen, uten å kalle g.
#| show-test-hints: true
def startpunkt(x, t, c):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(startpunkt(3, 0, 2)), "Når t er null, er signalet fremdeles i startposisjonen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (7)) < 1e-8)(startpunkt(1, 2, 3)), "I 1.2 står c på høyre side av ligningen. Hvor var signalet før det flyttet seg mot venstre?"
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(startpunkt(-1, 0.5, -2)), "Sjekk verdien av startpunkt(-1, 0.5, -2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(startpunkt(4, 2, 0)), "Sjekk verdien av startpunkt(4, 2, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(startpunkt(0,.5,1)), "startpunkt(0,.5,1) skal gi 0.5."

## RIGHT ##
def startpunkt(x, t, c):
    return x+c*t

## WRONG ##
def startpunkt(x, t, c):
    return x-c*t
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Bytt startprofil

Startkoden beregner $u(x,t)=g(x+t)$ med $g(s)=s$. Endre `signal(x, t)` slik at den returnerer verdien i posisjon $x$ ved tiden $t$ for $g(s)=s^2$. Behold $s=x+t$. For eksempel skal `signal(1, 2)` nå gi 9 i stedet for 3.

```{py-exercise}
#| label: pde-1-signal
#| caption: Bytt startprofil
#| task: Startkoden beregner u(x,t)=g(x+t) med g(s)=s. Endre signal(x, t) slik at den returnerer verdien i posisjon x ved tiden t for g(s)=s^2. Behold s=x+t. For eksempel skal signal(1, 2) nå gi 9 i stedet for 3.
#| show-test-hints: true
def signal(x, t):
    s = x + t
    return s

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(signal(-2, 0)), "Bruk den nye profilen på hele det forskjøvne argumentet."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(signal(1, 2)), "Sjekk verdien av signal(1, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(signal(-1, 1)), "Sjekk verdien av signal(-1, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(signal(0, 0.5)), "Sjekk verdien av signal(0, 0.5)."

## RIGHT ##
def signal(x, t):
    s = x + t
    return s**2

## WRONG ##
def signal(x, t):
    s = x + t
    return s
```

#### 5. En lineær kombinasjon av de deriverte

Du får de partiellderiverte $u_x$ og $u_y$ i samme punkt som `ux` og `uy`. Startkoden gir $u_x^2+u_y$. Endre `operator(ux, uy)` slik at den returnerer $2u_x+u_y$. For eksempel skal `operator(3, 2)` gi 8.

```{py-exercise}
#| label: pde-1-operator
#| caption: En lineær kombinasjon av de deriverte
#| task: Du får de partiellderiverte u_x og u_y i samme punkt som ux og uy. Startkoden gir u_x^2+u_y. Endre operator(ux, uy) slik at den returnerer 2u_x+u_y. For eksempel skal operator(3, 2) gi 8.
#| show-test-hints: true
def operator(ux, uy):
    return ux**2 + uy

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(operator(3, 2)), "En faktor på to og en eksponent på to har ulik virkning."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(operator(-1, 1)), "Sjekk verdien av operator(-1, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(operator(0, 4)), "Sjekk verdien av operator(0, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(operator(1, -2)), "Sjekk verdien av operator(1, -2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(operator(.25,0)), "operator(.25,0) skal gi 0.5."

## RIGHT ##
def operator(ux, uy):
    return 2*ux + uy

## WRONG ##
def operator(ux, uy):
    return ux**2 + uy
```

### 6. Feilsøking – hvilken vei går bølgen? {#feilsoking}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

En sensor følger en bølgetopp. Ved $t=0$ er høyden $u(x,0)=e^{-x^2}$. Vi skal løse $u_t=2u_x$ på hele tallinjen. Koden gir riktig startprofil, men beveger toppen seg riktig vei?

Se på `x` og `start` før du kjører programmet. Hvilken $x$-verdi gir størst høyde ved start? Ved $t=0{,}5$ skal toppen ha flyttet seg. Skal den ligge til venstre eller til høyre for startposisjonen?

Finn hvor toppen skal ligge ved $t=0{,}5$. Rett uttrykket for løsningen og kjør på nytt. Kontroller også ved $t=0{,}25$.

```{pyodide-python}
#| label: debug-pde-1
#| task: Undersøk om bølgetoppen beveger seg slik transportligningen krever. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 1. Startkoden har én feil.
def bolgetopp(t):
    import numpy as np
    import matplotlib.pyplot as plt

    x = np.linspace(-3, 3, 601)
    start = np.exp(-x**2)
    u = np.exp(-(x - 2*t)**2)

    fig, ax = plt.subplots()
    ax.plot(x, start, "--", label="Start")
    ax.plot(x, u, label=f"t = {t}")
    ax.set(xlabel="x", ylabel="Høyde")
    ax.legend()
    plt.show()
    return x[np.argmax(u)]

print("Toppen ligger ved x =", bolgetopp(0.5))
```
