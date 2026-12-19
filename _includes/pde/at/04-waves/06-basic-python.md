### Fluks og bevaringslover

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Fluks for Burgers ligning

Fullfør `fluks(u)` som returnerer fluksen $f(u)=u^2/2$ i Burgers ligning.

```{py-exercise}
#| label: pde-4-fluks
#| caption: Fluks for Burgers ligning
#| task: Fullfør fluks(u) som returnerer fluksen f(u)=u^2/2 i Burgers ligning.
#| show-test-hints: true
def fluks(u):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(fluks(-2)), "Fluksen er halvparten av kvadratet."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(fluks(0)), "Sjekk verdien av fluks(0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(fluks(3)), "Sjekk verdien av fluks(3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.125)) < 1e-8)(fluks(0.5)), "Sjekk verdien av fluks(0.5)."

## RIGHT ##
def fluks(u):
    return u**2/2

## WRONG ##
def fluks(u):
    return u**2
```

#### 2. Netto endring i mengde

Fullfør `endring(inn, ut, dt)` som gir endringen i mengde etter `dt` sekunder. `inn` og `ut` er antall enheter som strømmer inn og ut per sekund.

```{py-exercise}
#| label: pde-4-endring
#| caption: Netto endring i mengde
#| task: Fullfør endring(inn, ut, dt) som gir endringen i mengde etter dt sekunder. inn og ut er antall enheter som strømmer inn og ut per sekund.
#| show-test-hints: true
def endring(inn, ut, dt):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(endring(3, 1, 2)), "Mengden øker når mer strømmer inn enn ut."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1.5)) < 1e-8)(endring(1, 4, 0.5)), "Sjekk verdien av endring(1, 4, 0.5)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(endring(2, 2, 3)), "Sjekk verdien av endring(2, 2, 3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(endring(2, 0, 0)), "Sjekk verdien av endring(2, 0, 0)."

## RIGHT ##
def endring(inn, ut, dt):
    return (inn-ut)*dt

## WRONG ##
def endring(inn, ut, dt):
    return (ut-inn)*dt
```

#### 3. En startprofil med sprang

Fullfør `sprang(x, v, h)`. Returner verdien `v` til venstre for null og verdien `h` til høyre for null. I selve spranget, ved $x=0$, skal du bruke `h`. Bruk gjerne `if` og `else`.

```{py-exercise}
#| label: pde-4-sprang
#| caption: En startprofil med sprang
#| task: Fullfør sprang(x, v, h). Returner verdien v til venstre for null og verdien h til høyre for null. I selve spranget, ved x=0, skal du bruke h. Bruk gjerne if og else.
#| show-test-hints: true
def sprang(x, v, h):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(sprang(-1, 2, -1)), "Når x er negativ, skal du velge verdien til venstre."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(sprang(1, 2, -1)), "Sjekk verdien av sprang(1, 2, -1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(sprang(0, 4, 5)), "Ved x = 0 bruker vi verdien til høyre."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(sprang(-0.5, -3, 7)), "Sjekk verdien av sprang(-0.5, -3, 7)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(sprang(-1,.5,0)), "sprang(-1,.5,0) skal gi 0.5."

## RIGHT ##
def sprang(x, v, h):
    return v if x < 0 else h

## WRONG ##
def sprang(x, v, h):
    return v if x <= 0 else h
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Sjokk, fortynning eller konstant verdi

I Burgers ligning er `v` verdien til venstre og `h` verdien til høyre. Endre `bolge(v, h)`. Returner `"konstant"` når verdiene er like, `"sjokk"` når venstre verdi er størst og `"fortynning"` når høyre verdi er størst.

```{py-exercise}
#| label: pde-4-bolge
#| caption: Sjokk, fortynning eller konstant verdi
#| task: I Burgers ligning er v verdien til venstre og h verdien til høyre. Endre bolge(v, h). Returner "konstant" når verdiene er like, "sjokk" når venstre verdi er størst og "fortynning" når høyre verdi er størst.
#| show-test-hints: true
def bolge(v, h):
    if v == h:
        return "konstant"
    return "sprang"

## TESTS ##
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sjokk')(bolge(1, -1)), "Sammenlign verdiene på hver side av spranget, også når de er negative."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'fortynning')(bolge(-1, 1)), "Sjekk verdien av bolge(-1, 1)."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'konstant')(bolge(2, 2)), "Sjekk verdien av bolge(2, 2)."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'fortynning')(bolge(-2, -1)), "Sjekk verdien av bolge(-2, -1)."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sjokk')(bolge(-1, -2)), "bolge(-1, -2) skal gi sjokk."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'fortynning')(bolge(1, 2)), "bolge(1, 2) skal gi fortynning."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sjokk')(bolge(3, 1)), "bolge(3, 1) skal gi sjokk."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sjokk')(bolge(0, -1)), "bolge(0, -1) skal gi sjokk."

## RIGHT ##
def bolge(v, h):
    if v == h:
        return "konstant"
    return "sjokk" if v > h else "fortynning"

## WRONG ##
def bolge(v, h):
    if v == h:
        return "konstant"
    return "sprang"
```

#### 5. Bruk fluksen i Burgers ligning

Startkoden bruker fluksen $f(u)=u$. Endre bare fluksfunksjonen til $f(u)=u^2/2$. Behold oppdateringen med naboverdiene `v` og `h` og forholdet `r` mellom tidssteg og romsteg. Se etter `def f(u)` inne i `steg`. Det er den innerste linjen med `return` som skal endres.

```{py-exercise}
#| label: pde-4-steg
#| caption: Bruk fluksen i Burgers ligning
#| task: Startkoden bruker fluksen f(u)=u. Endre bare fluksfunksjonen til f(u)=u^2/2. Behold oppdateringen med naboverdiene v og h og forholdet r mellom tidssteg og romsteg. Se etter def f(u) inne i steg. Det er den innerste linjen med return som skal endres.
#| show-test-hints: true
def steg(v, h, r):
    def f(u):
        return u
    return (v+h)/2 - r*(f(h)-f(v))/2

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(steg(-1, 1, 0.5)), "Bruk den nye fluksen på hver nabo før du tar differansen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(steg(0, 4, 0.25)), "Sjekk verdien av steg(0, 4, 0.25)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(steg(2, 2, 0.2)), "Sjekk verdien av steg(2, 2, 0.2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2.5)) < 1e-8)(steg(3, 1, 0.25)), "Sjekk verdien av steg(3, 1, 0.25)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(steg(0, 1, 1)), "steg(0, 1, 1) skal gi 0.25."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1.3125)) < 1e-8)(steg(-2, -1, 0.25)), "steg(-2, -1, 0.25) skal gi -1.3125."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.5)) < 1e-8)(steg(0, 4, 0.125)), "Sjekk verdien av steg(0, 4, 0.125)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.1875)) < 1e-8)(steg(0, 0.5, 1)), "Naboverdien 0,5 gir fluksen 0,125. Behold desimalene i beregningen."

## RIGHT ##
def steg(v, h, r):
    def f(u):
        return u**2/2
    return (v+h)/2 - r*(f(h)-f(v))/2

## WRONG ##
def steg(v, h, r):
    def f(u):
        return u
    return (v+h)/2 - r*(f(h)-f(v))/2
```

### 6. Feilsøking – et sjokk som går for fort {#feilsoking}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

I Burgers ligning $u_t+(u^2/2)_x=0$ går verdien fra 1 til 0 ved $x=0$. Sjokket skal ha hastighet $1/2$. Programmet bruker Lax–Friedrichs-metoden på $[-1,1]$ med faste verdier ved endene.

Se på startprofilen `u` før du kjører koden. Ved $x=0$ er venstre nabo 1 og høyre nabo 0. Hvilke to tall skal fluksfunksjonen gi for disse naboene?

Kjør koden og sammenlign den beregnede posisjonen ved $t=0{,}4$ med $x=0{,}2$. Finn feilen i modellen. Behold tidssteget. Kontroller også ved $t=0{,}2$. Et avvik på inntil to romsteg er greit.

```{pyodide-python}
#| label: debug-pde-4
#| task: Sammenlign den beregnede sjokkfarten med farten i Burgers ligning. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 4. Startkoden har én feil.
def sjokkposisjon(steg):
    import numpy as np

    def fluks(u):
        return u**2

    x = np.linspace(-1, 1, 201)
    dx, dt = x[1] - x[0], 0.004
    u = np.where(x < 0, 1.0, 0.0)
    for n in range(steg):
        v, h = u[:-2], u[2:]
        u[1:-1] = (v + h)/2 - dt/(2*dx)*(fluks(h) - fluks(v))
    # Første punkt der høyden er under halvparten.
    return x[np.where(u < 0.5)[0][0]]

print(f"Sjokkets posisjon: {sjokkposisjon(100):.2f}")
```
