### Transportligningen

Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Følg signalet bakover

For $u_t+a u_x=0$ forflytter signalet seg med hastighet $a$. Fullfør `fot(x, t, a)` som finner startposisjonen til signalet som er ved $x$ etter tiden $t$.

```{py-exercise}
#| label: pde-3-fot
#| caption: Følg signalet bakover
#| task: For u_t+a u_x=0 forflytter signalet seg med hastighet a. Fullfør fot(x, t, a) som finner startposisjonen til signalet som er ved x etter tiden t.
#| show-test-hints: true
def fot(x, t, a):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(fot(3, 2, 1)), "Trekk den tilbakelagte strekningen fra sluttposisjonen."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(fot(-2, 1, -3)), "Sjekk verdien av fot(-2, 1, -3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(fot(4, 0, 3)), "Sjekk verdien av fot(4, 0, 3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-0.5)) < 1e-8)(fot(1, 0.5, 3)), "Sjekk verdien av fot(1, 0.5, 3)."

## RIGHT ##
def fot(x, t, a):
    return x-a*t

## WRONG ##
def fot(x, t, a):
    return x+a*t
```

#### 2. Transporter en profil

Startprofilen er $f(x)=x^2$. Fullfør `profil(x, t)` som gir verdien ved $x$ etter at profilen har flyttet seg mot høyre med fart 2 i tiden $t$.

```{py-exercise}
#| label: pde-3-profil
#| caption: Transporter en profil
#| task: Startprofilen er f(x)=x^2. Fullfør profil(x, t) som gir verdien ved x etter at profilen har flyttet seg mot høyre med fart 2 i tiden t.
#| show-test-hints: true
def profil(x, t):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(profil(1, 0)), "Finn startposisjonen før du beregner funksjonsverdien."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(profil(2, 1)), "Sjekk verdien av profil(2, 1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(profil(-1, 1)), "Sjekk verdien av profil(-1, 1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(profil(3, 0.5)), "Sjekk verdien av profil(3, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(profil(.5,0)), "profil(.5,0) skal gi 0.25."

## RIGHT ##
def profil(x, t):
    return (x-2*t)**2

## WRONG ##
def profil(x, t):
    return x**2-2*t
```

#### 3. Hvor kommer signalet inn?

Fullfør `innstrom(a)` som gir teksten `"venstre"` eller `"høyre"` for siden der signalet kommer inn i intervallet. Hastigheten $a$ er positiv mot høyre og aldri null.

```{py-exercise}
#| label: pde-3-innstrom
#| caption: Hvor kommer signalet inn?
#| task: Fullfør innstrom(a) som gir teksten "venstre" eller "høyre" for siden der signalet kommer inn i intervallet. Hastigheten a er positiv mot høyre og aldri null.
#| show-test-hints: true
def innstrom(a):
    pass

## TESTS ##
assert (lambda resultat: resultat == 'venstre')(innstrom(2)), "Når signalet beveger seg mot høyre, hvor kommer det da fra?"
assert (lambda resultat: resultat == 'høyre')(innstrom(-3)), "Sjekk verdien av innstrom(-3)."
assert (lambda resultat: resultat == 'høyre')(innstrom(-0.1)), "Sjekk verdien av innstrom(-0.1)."
assert (lambda resultat: resultat == 'venstre')(innstrom(0.5)), "Sjekk verdien av innstrom(0.5)."

## RIGHT ##
def innstrom(a):
    return "venstre" if a > 0 else "høyre"

## WRONG ##
def innstrom(a):
    return "høyre" if a > 0 else "venstre"
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Tidsavhengig randverdi

Et signal kommer inn fra venstre. Koden setter den første verdien i listen til null. Endre venstre randverdi til $2t$. Returner listen med alle de andre verdiene uendret, også den ved utgangen.

```{py-exercise}
#| label: pde-3-rand
#| caption: Tidsavhengig randverdi
#| task: Et signal kommer inn fra venstre. Koden setter den første verdien i listen til null. Endre venstre randverdi til 2t. Returner listen med alle de andre verdiene uendret, også den ved utgangen.
#| show-test-hints: true
def rand(u, t):
    v = u.copy()
    v[0] = 0
    return v

## TESTS ##
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 3 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 4, 5))))(rand([1, 4, 5], 1)), "Den venstre randen har indeks 0."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 4 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, -2, 4, 8))))(rand([3, -2, 4, 8], 0.25)), "Sjekk verdien av rand([3, -2, 4, 8], 0.25)."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 3 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 1, 3))))(rand([2, 1, 3], 0)), "Sjekk verdien av rand([2, 1, 3], 0)."

## RIGHT ##
def rand(u, t):
    v = u.copy()
    v[0] = 2*t
    return v

## WRONG ##
def rand(u, t):
    v = u.copy()
    v[0] = 0
    return v
```

#### 5. Ett steg med Lax–Friedrichs

Koden tar gjennomsnittet av naboene `v` til venstre og `h` til høyre. Trekk også fra transportleddet $r(h-v)/2$, der $r$ er hastighet ganger tidssteg delt på romsteg.

```{py-exercise}
#| label: pde-3-lax
#| caption: Ett steg med Lax–Friedrichs
#| task: Koden tar gjennomsnittet av naboene v til venstre og h til høyre. Trekk også fra transportleddet r(h-v)/2, der r er hastighet ganger tidssteg delt på romsteg.
#| show-test-hints: true
def lax(v, h, r):
    snitt = (v+h)/2
    return snitt

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(lax(2, 6, 1)), "Trekk fra korreksjonen. Når r er 1, skal resultatet bli venstre verdi."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(lax(1, 3, 0)), "Sjekk verdien av lax(1, 3, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(lax(5, 1, 0.5)), "Sjekk verdien av lax(5, 1, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(lax(-1, 3, -0.5)), "Sjekk verdien av lax(-1, 3, -0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(lax(0,1,.5)), "lax(0,1,.5) skal gi 0.25."

## RIGHT ##
def lax(v, h, r):
    snitt = (v+h)/2
    return snitt - r*(h-v)/2

## WRONG ##
def lax(v, h, r):
    snitt = (v+h)/2
    return snitt
```
