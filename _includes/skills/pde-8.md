### Temperaturen i en plate

Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Starttemperaturen

Starttemperaturen i punktet $(x,y)$ inne i en plate er $u(x,y,0)=y$. Fullfør `start(x, y)` som returnerer denne temperaturen. Du får bare punkter der $0<x<1$ og $0<y<1$.

```{py-exercise}
#| label: pde-8-start
#| caption: Starttemperaturen
#| task: Starttemperaturen i punktet (x,y) inne i en plate er u(x,y,0)=y. Fullfør start(x, y) som returnerer denne temperaturen. Du får bare punkter der 0<x<1 og 0<y<1.
#| show-test-hints: true
def start(x, y):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(start(0.25, 0.5)), "Punkter med samme y skal ha samme starttemperatur."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(start(0.75, 0.5)), "Sjekk verdien av start(0.75, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(start(0.75, 0.25)), "Sjekk verdien av start(0.75, 0.25)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.75)) < 1e-8)(start(0.2, 0.75)), "Sjekk verdien av start(0.2, 0.75)."

## RIGHT ##
def start(x, y):
    return y

## WRONG ##
def start(x, y):
    return x
```

#### 2. Neste temperatur

I et punkt er temperaturen nå `u`. Du får verdien av $Lu$ som `lu` og verdien av $F$ som `f`. Fullfør `ny(u, lu, f, dt)` som returnerer temperaturen i samme punkt etter ett tidssteg `dt`. Bruk Eulers metode forover på $u_t=Lu-F$.

```{py-exercise}
#| label: pde-8-ny
#| caption: Neste temperatur
#| task: I et punkt er temperaturen nå u. Du får verdien av Lu som lu og verdien av F som f. Fullfør ny(u, lu, f, dt) som returnerer temperaturen i samme punkt etter ett tidssteg dt. Bruk Eulers metode forover på u_t=Lu-F.
#| show-test-hints: true
def ny(u, lu, f, dt):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(ny(1, 4, 2, 0.5)), "Tidssteget skal gange hele endringsraten."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2.7)) < 1e-8)(ny(3, -2, 1, 0.1)), "Sjekk verdien av ny(3, -2, 1, 0.1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(ny(4, 2, 2, 0.25)), "Sjekk verdien av ny(4, 2, 2, 0.25)."

## RIGHT ##
def ny(u, lu, f, dt):
    return u+dt*(lu-f)

## WRONG ##
def ny(u, lu, f, dt):
    return u+dt*lu-f
```

#### 3. Velg tidssteg til en animasjon

Første bilde har nummer 0 og viser tidssteg 0. Fullfør `bilde(k, hopp)` som returnerer tidssteget til bilde nummer `k` når det er `hopp` tidssteg mellom to bilder. Returner et heltall.

```{py-exercise}
#| label: pde-8-bilde
#| caption: Velg tidssteg til en animasjon
#| task: Første bilde har nummer 0 og viser tidssteg 0. Fullfør bilde(k, hopp) som returnerer tidssteget til bilde nummer k når det er hopp tidssteg mellom to bilder. Returner et heltall.
#| show-test-hints: true
def bilde(k, hopp):
    pass

## TESTS ##
assert (lambda resultat: type(resultat) is int and abs(resultat - (0)) < 1e-8)(bilde(0, 100)), "Tell hvor mange hopp som er gjort siden bilde 0."
assert (lambda resultat: type(resultat) is int and abs(resultat - (200)) < 1e-8)(bilde(2, 100)), "Sjekk verdien av bilde(2, 100)."
assert (lambda resultat: type(resultat) is int and abs(resultat - (12)) < 1e-8)(bilde(3, 4)), "Sjekk verdien av bilde(3, 4)."
assert (lambda resultat: type(resultat) is int and abs(resultat - (5)) < 1e-8)(bilde(5, 1)), "Sjekk verdien av bilde(5, 1)."

## RIGHT ##
def bilde(k, hopp):
    return k*hopp

## WRONG ##
def bilde(k, hopp):
    return k+hopp
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Velg tidspunkt

Listen `u` har én rad med temperaturer for hvert tidssteg. Koden henter temperaturen i posisjon `p` ved start. Endre den til å bruke det valgte tidssteget `steg`. Indeksene starter på null.

```{py-exercise}
#| label: pde-8-temperatur
#| caption: Velg tidspunkt
#| task: Listen u har én rad med temperaturer for hvert tidssteg. Koden henter temperaturen i posisjon p ved start. Endre den til å bruke det valgte tidssteget steg. Indeksene starter på null.
#| show-test-hints: true
def temperatur(u, steg, p):
    return u[0][p]

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(temperatur([[1, 2], [3, 4]], 1, 0)), "Den første indeksen velger tidspunktet."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (7)) < 1e-8)(temperatur([[3, 7], [9, 2]], 0, 1)), "Sjekk verdien av temperatur([[3, 7], [9, 2]], 0, 1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(temperatur([[1], [2], [4]], 2, 0)), "Sjekk verdien av temperatur([[1], [2], [4]], 2, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(temperatur([[.5]],0,0)), "temperatur([[.5]],0,0) skal gi 0.5."

## RIGHT ##
def temperatur(u, steg, p):
    return u[steg][p]

## WRONG ##
def temperatur(u, steg, p):
    return u[0][p]
```

#### 5. Unngå bilder uten data

Startkoden viser alle de $n$ lagrede tidsstegene. Endre den til å returnere en liste med heltall som starter på 0 og øker med `hopp` om gangen. Alle verdier skal være mindre enn `n`. Både n og hopp er positive heltall.

```{py-exercise}
#| label: pde-8-rammer
#| caption: Unngå bilder uten data
#| task: Startkoden viser alle de n lagrede tidsstegene. Endre den til å returnere en liste med heltall som starter på 0 og øker med hopp om gangen. Alle verdier skal være mindre enn n. Både n og hopp er positive heltall.
#| show-test-hints: true
def rammer(n, hopp):
    return list(range(n))

## TESTS ##
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 3 and all(type(x) is int and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 3, 6))))(rammer(7, 3)), "Sjekk både steglengden og den øvre grensen i range."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 2 and all(type(x) is int and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 3))))(rammer(6, 3)), "Sjekk verdien av rammer(6, 3)."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 1 and all(type(x) is int and abs(x-y) < 1e-8 for x, y in zip(resultat, (0,))))(rammer(1, 5)), "Sjekk verdien av rammer(1, 5)."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 4 and all(type(x) is int and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 1, 2, 3))))(rammer(4, 1)), "Sjekk verdien av rammer(4, 1)."

## RIGHT ##
def rammer(n, hopp):
    return list(range(0, n, hopp))

## WRONG ##
def rammer(n, hopp):
    return list(range(n))
```
