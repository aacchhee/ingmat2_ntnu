### Varme og tidssteg

Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Tidspunkt i simuleringen

Fullfør `tid(t0, n, dt)` som gir tiden etter $n$ steg av lengde `dt` fra starttidspunktet `t0`.

```{py-exercise}
#| label: pde-6-tid
#| caption: Tidspunkt i simuleringen
#| task: Fullfør tid(t0, n, dt) som gir tiden etter n steg av lengde dt fra starttidspunktet t0.
#| show-test-hints: true
def tid(t0, n, dt):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(tid(2, 0, 0.1)), "Ta med starttidspunktet også når n er null."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(tid(0, 4, 0.25)), "Sjekk verdien av tid(0, 4, 0.25)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(tid(-1, 3, 0.5)), "Sjekk verdien av tid(-1, 3, 0.5)."

## RIGHT ##
def tid(t0, n, dt):
    return t0 + n*dt

## WRONG ##
def tid(t0, n, dt):
    return n*dt
```

#### 2. Ett Euler-steg

Fullfør `euler(u, rate, dt)` som returnerer temperaturen etter ett steg med Eulers metode forover. `u` er temperaturen nå, `rate` er temperaturendringen per sekund og `dt` er antall sekunder i steget.

```{py-exercise}
#| label: pde-6-euler
#| caption: Ett Euler-steg
#| task: Fullfør euler(u, rate, dt) som returnerer temperaturen etter ett steg med Eulers metode forover. u er temperaturen nå, rate er temperaturendringen per sekund og dt er antall sekunder i steget.
#| show-test-hints: true
def euler(u, rate, dt):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (19)) < 1e-8)(euler(20, -2, 0.5)), "Gang endringen per sekund med antall sekunder."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(euler(4, 3, 2)), "Sjekk verdien av euler(4, 3, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(euler(5, 0, 0.1)), "Sjekk verdien av euler(5, 0, 0.1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (19.75)) < 1e-8)(euler(20,-1,.25)), "euler(20,-1,.25) skal gi 19.75."

## RIGHT ##
def euler(u, rate, dt):
    return u + dt*rate

## WRONG ##
def euler(u, rate, dt):
    return u + rate
```

#### 3. Endring per sekund

For ett punkt i systemet $u_t=Au-F$ får du verdien av $Au$ i `au` og av $F$ i `f`. Fullfør `rate(au, f)` som returnerer endringen per sekund.

```{py-exercise}
#| label: pde-6-rate
#| caption: Endring per sekund
#| task: For ett punkt i systemet u_t=Au-F får du verdien av Au i au og av F i f. Fullfør rate(au, f) som returnerer endringen per sekund.
#| show-test-hints: true
def rate(au, f):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(rate(5, 2)), "Sjekk fortegnet til F i ligningen."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(rate(-1, -3)), "Sjekk verdien av rate(-1, -3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(rate(4, 4)), "Sjekk verdien av rate(4, 4)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(rate(.5,0)), "rate(.5,0) skal gi 0.5."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(rate(1, 3)), "rate(1, 3) skal gi -2."

## RIGHT ##
def rate(au, f):
    return au-f

## WRONG ##
def rate(au, f):
    return au+f
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Juster tidssteget

I tre nabopunkter er temperaturene `v` til venstre, `m` i midten og `h` til høyre. Startkoden bruker faktoren 0,25. Endre `oppdater(v, m, h, r)` slik at den bruker faktoren `r` og returnerer den nye temperaturen i midten.

```{py-exercise}
#| label: pde-6-oppdater
#| caption: Juster tidssteget
#| task: I tre nabopunkter er temperaturene v til venstre, m i midten og h til høyre. Startkoden bruker faktoren 0,25. Endre oppdater(v, m, h, r) slik at den bruker faktoren r og returnerer den nye temperaturen i midten.
#| show-test-hints: true
def oppdater(v, m, h, r):
    return m + 0.25*(v-2*m+h)

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(oppdater(0, 10, 0, 0.1)), "Ved r lik null skal temperaturen være uendret."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(oppdater(5, 1, 3, 0.5)), "Sjekk verdien av oppdater(5, 1, 3, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(oppdater(2, 2, 2, 0.3)), "Sjekk verdien av oppdater(2, 2, 2, 0.3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(oppdater(1, 3, 0, 0)), "Sjekk verdien av oppdater(1, 3, 0, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(oppdater(0,1,0,.25)), "oppdater(0,1,0,.25) skal gi 0.5."

## RIGHT ##
def oppdater(v, m, h, r):
    return m + r*(v-2*m+h)

## WRONG ##
def oppdater(v, m, h, r):
    return m + 0.25*(v-2*m+h)
```

#### 5. Ta hensyn til romsteget

Startkoden antar at avstanden mellom nabopunktene er 1. Endre `faktor(dt, dx)` slik at den returnerer tidssteget `dt` delt på kvadratet av avstanden `dx`. Dette er faktoren i varmeligningen når diffusjonskoeffisienten er 1.

```{py-exercise}
#| label: pde-6-faktor
#| caption: Ta hensyn til romsteget
#| task: Startkoden antar at avstanden mellom nabopunktene er 1. Endre faktor(dt, dx) slik at den returnerer tidssteget dt delt på kvadratet av avstanden dx. Dette er faktoren i varmeligningen når diffusjonskoeffisienten er 1.
#| show-test-hints: true
def faktor(dt, dx):
    return dt

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.1)) < 1e-8)(faktor(0.1, 1)), "Når romsteget halveres med samme tidssteg, blir faktoren fire ganger så stor."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.4)) < 1e-8)(faktor(0.1, 0.5)), "Sjekk verdien av faktor(0.1, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(faktor(1, 2)), "Sjekk verdien av faktor(1, 2)."

## RIGHT ##
def faktor(dt, dx):
    return dt/dx**2

## WRONG ##
def faktor(dt, dx):
    return dt
```
