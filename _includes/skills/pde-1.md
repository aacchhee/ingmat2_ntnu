### Løsninger og transport

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Uavhengig av x

Skriv `flate(x, y)` for løsningen $f(x,y)=y^2$ av $f_x=0$. To punkt med samme y skal gi samme verdi.

```{py-exercise}
#| label: pde-1-flate
#| caption: Uavhengig av x
#| task: Skriv flate(x, y) for løsningen f(x,y)=y^2 av f_x=0. To punkt med samme y skal gi samme verdi.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(flate(0, 3)), "Hvilken koordinat kan du endre uten at høyden endrer seg?"
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(flate(4, 3)), "Hvilken koordinat kan du endre uten at høyden endrer seg?"
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(flate(-2, -1)), "Hvilken koordinat kan du endre uten at høyden endrer seg?"
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(flate(1, 0)), "Hvilken koordinat kan du endre uten at høyden endrer seg?"

## RIGHT ##
def flate(x, y):
    return y**2

## WRONG ##
def flate(x, y):
    return x**2
```

#### 2. Like partiellderiverte

Skriv `sumflate(x, y)` som returnerer $(x+y)^2$. Denne flaten oppfyller $f_x=f_y$.

```{py-exercise}
#| label: pde-1-sumflate
#| caption: Like partiellderiverte
#| task: Skriv sumflate(x, y) som returnerer (x+y)^2. Denne flaten oppfyller f_x=f_y.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(sumflate(1, 2)), "Legg sammen før du kvadrerer."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(sumflate(-2, 2)), "Legg sammen før du kvadrerer."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(sumflate(-3, 1)), "Legg sammen før du kvadrerer."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(sumflate(0, 0.5)), "Legg sammen før du kvadrerer."

## RIGHT ##
def sumflate(x, y):
    return (x+y)**2

## WRONG ##
def sumflate(x, y):
    return x**2+y**2
```

#### 3. Hvor startet signalet?

For $u_t=c u_x$ er løsningen $u(x,t)=g(x+ct)$. Skriv `startpunkt(x, t, c)` som returnerer argumentet til $g$.

```{py-exercise}
#| label: pde-1-startpunkt
#| caption: Hvor startet signalet?
#| task: For u_t=c u_x er løsningen u(x,t)=g(x+ct). Skriv startpunkt(x, t, c) som returnerer argumentet til g.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(startpunkt(3, 0, 2)), "I dette kapitlet står c på høyre side av ligningen. Kontroller fortegnet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (7)) < 1e-8)(startpunkt(1, 2, 3)), "I dette kapitlet står c på høyre side av ligningen. Kontroller fortegnet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(startpunkt(-1, 0.5, -2)), "I dette kapitlet står c på høyre side av ligningen. Kontroller fortegnet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(startpunkt(4, 2, 0)), "I dette kapitlet står c på høyre side av ligningen. Kontroller fortegnet."

## RIGHT ##
def startpunkt(x, t, c):
    return x+c*t

## WRONG ##
def startpunkt(x, t, c):
    return x-c*t
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Bytt startprofil

Koden transporterer startprofilen $g(s)=s$. Bytt til $g(s)=s^2$ uten å endre transporten.

```{py-exercise}
#| label: pde-1-signal
#| caption: Bytt startprofil
#| task: Endre funksjonen signal(x, t). Koden transporterer startprofilen g(s)=s. Bytt til g(s)=s^2 uten å endre transporten.
#| show-test-hints: true
def signal(x, t):
    s = x + t
    return s

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(signal(-2, 0)), "Bruk den nye profilen på hele det forskjøvne argumentet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(signal(1, 2)), "Bruk den nye profilen på hele det forskjøvne argumentet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(signal(-1, 1)), "Bruk den nye profilen på hele det forskjøvne argumentet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(signal(0, 0.5)), "Bruk den nye profilen på hele det forskjøvne argumentet."

## RIGHT ##
def signal(x, t):
    s = x + t
    return s**2

## WRONG ##
def signal(x, t):
    s = x + t
    return s
```

#### 5. Gjør operatoren lineær

Koden beregner $u_x^2+u_y$. Bytt ut kvadratet slik at den beregner den lineære kombinasjonen $2u_x+u_y$.

```{py-exercise}
#| label: pde-1-operator
#| caption: Gjør operatoren lineær
#| task: Endre funksjonen operator(ux, uy). Koden beregner u_x^2+u_y. Bytt ut kvadratet slik at den beregner den lineære kombinasjonen 2u_x+u_y.
#| show-test-hints: true
def operator(ux, uy):
    return ux**2 + uy

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(operator(3, 2)), "En faktor på to og en eksponent på to har ulik virkning."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(operator(-1, 1)), "En faktor på to og en eksponent på to har ulik virkning."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(operator(0, 4)), "En faktor på to og en eksponent på to har ulik virkning."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(operator(1, -2)), "En faktor på to og en eksponent på to har ulik virkning."

## RIGHT ##
def operator(ux, uy):
    return 2*ux + uy

## WRONG ##
def operator(ux, uy):
    return ux**2 + uy
```
