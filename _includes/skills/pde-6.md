### Varme og tidssteg

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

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
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(tid(2, 0, 0.1)), "Ta med starttidspunktet også når n er null."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(tid(0, 4, 0.25)), "Fire steg på 0,25 sekunder tar til sammen ett sekund."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(tid(-1, 3, 0.5)), "Legg tre halve sekunder til starttiden −1."

## RIGHT ##
def tid(t0, n, dt):
    return t0 + n*dt

## WRONG ##
def tid(t0, n, dt):
    return n*dt
```

#### 2. Ett Euler-steg

Fullfør `euler(u, rate, dt)` som returnerer temperaturen etter ett steg med Eulers metode forover. `u` er temperaturen nå, `rate` er temperaturendringen per sekund og `dt` er antall sekunder i steget. For eksempel skal `euler(20, -1, 0.5)` gi 19,5.

```{py-exercise}
#| label: pde-6-euler
#| caption: Ett Euler-steg
#| task: Fullfør euler(u, rate, dt) som returnerer temperaturen etter ett steg med Eulers metode forover. u er temperaturen nå, rate er temperaturendringen per sekund og dt er antall sekunder i steget. For eksempel skal euler(20, -1, 0.5) gi 19,5.
#| show-test-hints: true
def euler(u, rate, dt):
    pass

## TESTS ##
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (19)) < 1e-8)(euler(20, -2, 0.5)), "Gang endringen per sekund med antall sekunder."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(euler(4, 3, 2)), "Sjekk verdien av euler(4, 3, 2)."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(euler(5, 0, 0.1)), "Sjekk verdien av euler(5, 0, 0.1)."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (19.75)) < 1e-8)(euler(20,-1,.25)), "euler(20,-1,.25) skal gi 19.75."

## RIGHT ##
def euler(u, rate, dt):
    return u + dt*rate

## WRONG ##
def euler(u, rate, dt):
    return u + rate
```

#### 3. Endring per sekund

For ett punkt i systemet $u_t=Au-F$ får du verdien av $Au$ i `au` og av $F$ i `f`. Fullfør `rate(au, f)` som returnerer endringen per sekund. En negativ verdi betyr at temperaturen synker.

```{py-exercise}
#| label: pde-6-rate
#| caption: Endring per sekund
#| task: For ett punkt i systemet u_t=Au-F får du verdien av Au i au og av F i f. Fullfør rate(au, f) som returnerer endringen per sekund. En negativ verdi betyr at temperaturen synker.
#| show-test-hints: true
def rate(au, f):
    pass

## TESTS ##
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(rate(5, 2)), "Sjekk fortegnet til F i ligningen."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(rate(-1, -3)), "Sjekk verdien av rate(-1, -3)."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(rate(4, 4)), "Sjekk verdien av rate(4, 4)."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(rate(.5,0)), "rate(.5,0) skal gi 0.5."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(rate(1, 3)), "rate(1, 3) skal gi -2."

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
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(oppdater(0, 10, 0, 0.1)), "Med to kalde naboer og r = 0,1 skal temperaturen i midten synke fra 10 til 8."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(oppdater(5, 1, 3, 0.5)), "Når r = 0,5, blir svaret gjennomsnittet av naboverdiene."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(oppdater(2, 2, 2, 0.3)), "Tre like temperaturer skal gi uendret temperatur."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(oppdater(1, 3, 0, 0)), "Sjekk verdien av oppdater(1, 3, 0, 0)."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(oppdater(0,1,0,.25)), "oppdater(0,1,0,.25) skal gi 0.5."

## RIGHT ##
def oppdater(v, m, h, r):
    return m + r*(v-2*m+h)

## WRONG ##
def oppdater(v, m, h, r):
    return m + 0.25*(v-2*m+h)
```

#### 5. Ta hensyn til romsteget

Startkoden antar at avstanden mellom nabopunktene er 1. Endre `faktor(dt, dx)` slik at den returnerer tidssteget `dt` delt på kvadratet av avstanden `dx`. Dette er faktoren i varmeligningen når diffusjonskoeffisienten er 1. Her er `dx` positiv. Faktoren er den samme som `r` i oppgave 4. Halverer du `dx` uten å endre `dt`, blir faktoren fire ganger så stor.

```{py-exercise}
#| label: pde-6-faktor
#| caption: Ta hensyn til romsteget
#| task: Startkoden antar at avstanden mellom nabopunktene er 1. Endre faktor(dt, dx) slik at den returnerer tidssteget dt delt på kvadratet av avstanden dx. Dette er faktoren i varmeligningen når diffusjonskoeffisienten er 1. Her er dx positiv. Faktoren er den samme som r i oppgave 4. Halverer du dx uten å endre dt, blir faktoren fire ganger så stor.
#| show-test-hints: true
def faktor(dt, dx):
    return dt

## TESTS ##
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0.1)) < 1e-8)(faktor(0.1, 1)), "Når romsteget halveres med samme tidssteg, blir faktoren fire ganger så stor."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0.4)) < 1e-8)(faktor(0.1, 0.5)), "Sjekk verdien av faktor(0.1, 0.5)."
assert (lambda resultat: hasattr(resultat, "__float__") and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(faktor(1, 2)), "Sjekk verdien av faktor(1, 2)."

## RIGHT ##
def faktor(dt, dx):
    return dt/dx**2

## WRONG ##
def faktor(dt, dx):
    return dt
```

### 6. Feilsøking – en stav som nesten ikke kjøles ned {#feilsoking}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

En stav har starttemperatur $u(x,0)=\sin(\pi x)$ for $0\le x\le 1$. Endene holdes på null. Løsningen av $u_t=u_{xx}$ er $u(x,t)=e^{-\pi^2t}\sin(\pi x)$.

Kjør koden. Ved $t=0{,}1$ skal temperaturen i midten være omtrent 0,373. Programmet gir et annet svar selv om tidssteget er lite. Finn faktoren som er feil i Euler-steget. Kontroller at feilen er under 0,002 med både 20 og 40 delintervaller.

```{pyodide-python}
#| label: debug-pde-6
# Feilsøking 6. Startkoden har én feil.
def stav_midt(n):
    import numpy as np

    x = np.linspace(0, 1, n + 1)
    dx = 1/n
    dt = 0.4 * dx**2
    r = dt / dx
    u = np.sin(np.pi*x)
    u[[0, -1]] = 0
    for steg in range(round(0.1/dt)):
        u[1:-1] += r * (u[:-2] - 2*u[1:-1] + u[2:])
    return u[n//2]

print("Temperatur i midten:", stav_midt(20))
```

::: {.callout-tip collapse="true"}
#### Forklaring og kontroll

Bruk `r = dt / dx**2`. Det er den andrederiverte som bestemmer hvor fort temperaturen endres. Derfor må differansen deles på kvadratet av avstanden. Nå er $r=0{,}4$ på begge rutenettene, innenfor stabilitetsgrensen $1/2$.
:::
