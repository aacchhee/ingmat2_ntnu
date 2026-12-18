### Varme og tidssteg

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Tidspunkt i simuleringen

Skriv `tid(t0, n, dt)` som gir tiden etter $n$ steg av lengde `dt` fra starttidspunktet `t0`.

```{py-exercise}
#| label: pde-6-tid
#| caption: Tidspunkt i simuleringen
#| task: Skriv tid(t0, n, dt) som gir tiden etter n steg av lengde dt fra starttidspunktet t0.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(tid(2, 0, 0.1)), "Ta med starttidspunktet også når n er null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(tid(0, 4, 0.25)), "Ta med starttidspunktet også når n er null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(tid(-1, 3, 0.5)), "Ta med starttidspunktet også når n er null."

## RIGHT ##
def tid(t0, n, dt):
    return t0 + n*dt

## WRONG ##
def tid(t0, n, dt):
    return n*dt
```

#### 2. Ett Euler-steg

Skriv `euler(u, rate, dt)` som gir ny temperatur etter ett forlengs Euler-steg. Du får temperaturen nå, endring per sekund og tidssteget i sekunder.

```{py-exercise}
#| label: pde-6-euler
#| caption: Ett Euler-steg
#| task: Skriv euler(u, rate, dt) som gir ny temperatur etter ett forlengs Euler-steg. Du får temperaturen nå, endring per sekund og tidssteget i sekunder.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (19)) < 1e-8)(euler(20, -2, 0.5)), "Gang endringen per sekund med antall sekunder."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(euler(4, 3, 2)), "Gang endringen per sekund med antall sekunder."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(euler(5, 0, 0.1)), "Gang endringen per sekund med antall sekunder."

## RIGHT ##
def euler(u, rate, dt):
    return u + dt*rate

## WRONG ##
def euler(u, rate, dt):
    return u + rate
```

#### 3. Endring per sekund

For ett punkt i systemet $u_t=Au-F$ får du verdien av $Au$ i `au` og av $F$ i `f`. Skriv `rate(au, f)` som returnerer endringen per sekund.

```{py-exercise}
#| label: pde-6-rate
#| caption: Endring per sekund
#| task: For ett punkt i systemet u_t=Au-F får du verdien av Au i au og av F i f. Skriv rate(au, f) som returnerer endringen per sekund.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(rate(5, 2)), "Sjekk fortegnet til F i ligningen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(rate(-1, -3)), "Sjekk fortegnet til F i ligningen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(rate(4, 4)), "Sjekk fortegnet til F i ligningen."

## RIGHT ##
def rate(au, f):
    return au-f

## WRONG ##
def rate(au, f):
    return au+f
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Juster tidssteget

Koden bruker en fast faktor på 0,25. Endre den slik at den bruker den oppgitte faktoren `r` foran nabobidraget. Behold temperaturen i midten som utgangspunkt.

```{py-exercise}
#| label: pde-6-oppdater
#| caption: Juster tidssteget
#| task: Endre funksjonen oppdater(v, m, h, r). Koden bruker en fast faktor på 0,25. Endre den slik at den bruker den oppgitte faktoren r foran nabobidraget. Behold temperaturen i midten som utgangspunkt.
#| show-test-hints: true
def oppdater(v, m, h, r):
    return m + 0.25*(v-2*m+h)

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(oppdater(0, 10, 0, 0.1)), "Ved r lik null skal temperaturen være uendret."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(oppdater(5, 1, 3, 0.5)), "Ved r lik null skal temperaturen være uendret."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(oppdater(2, 2, 2, 0.3)), "Ved r lik null skal temperaturen være uendret."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(oppdater(1, 3, 0, 0)), "Ved r lik null skal temperaturen være uendret."

## RIGHT ##
def oppdater(v, m, h, r):
    return m + r*(v-2*m+h)

## WRONG ##
def oppdater(v, m, h, r):
    return m + 0.25*(v-2*m+h)
```

#### 5. Ta hensyn til romsteget

Startkoden antar romsteg 1. Endre den til å returnere forholdet mellom tidssteget og kvadratet av romsteget for varmeligningen med diffusjonskoeffisient 1.

```{py-exercise}
#| label: pde-6-faktor
#| caption: Ta hensyn til romsteget
#| task: Endre funksjonen faktor(dt, dx). Startkoden antar romsteg 1. Endre den til å returnere forholdet mellom tidssteget og kvadratet av romsteget for varmeligningen med diffusjonskoeffisient 1.
#| show-test-hints: true
def faktor(dt, dx):
    return dt

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.1)) < 1e-8)(faktor(0.1, 1)), "Når romsteget halveres med samme tidssteg, blir faktoren fire ganger så stor."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.4)) < 1e-8)(faktor(0.1, 0.5)), "Når romsteget halveres med samme tidssteg, blir faktoren fire ganger så stor."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(faktor(1, 2)), "Når romsteget halveres med samme tidssteg, blir faktoren fire ganger så stor."

## RIGHT ##
def faktor(dt, dx):
    return dt/dx**2

## WRONG ##
def faktor(dt, dx):
    return dt
```
