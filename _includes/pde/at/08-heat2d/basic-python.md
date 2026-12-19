### Temperaturen i en plate

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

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
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(start(0.25, 0.5)), "Punkter med samme y skal ha samme starttemperatur."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(start(0.75, 0.5)), "Sjekk verdien av start(0.75, 0.5)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(start(0.75, 0.25)), "Sjekk verdien av start(0.75, 0.25)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.75)) < 1e-8)(start(0.2, 0.75)), "Sjekk verdien av start(0.2, 0.75)."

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
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(ny(1, 4, 2, 0.5)), "Tidssteget skal gange hele endringsraten."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.625)) < 1e-8)(ny(0.5, -1, -2, 0.125)), "ny(0.5, -1, -2, 0.125) skal gi 0.625."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2.7)) < 1e-8)(ny(3, -2, 1, 0.1)), "Sjekk verdien av ny(3, -2, 1, 0.1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(ny(4, 2, 2, 0.25)), "Sjekk verdien av ny(4, 2, 2, 0.25)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(ny(0, -2, 0, 0.5)), "Start på null og følg endringen med riktig fortegn."

## RIGHT ##
def ny(u, lu, f, dt):
    return u+dt*(lu-f)

## WRONG ##
def ny(u, lu, f, dt):
    return u+dt*lu-f
```

#### 3. Velg tidssteg til en animasjon

Første bilde har nummer 0 og viser tidssteg 0. Fullfør `bilde(k, hopp)` som returnerer tidssteget til bilde nummer `k` når det er `hopp` tidssteg mellom to bilder. Returner et heltall. For eksempel skal `bilde(2, 100)` gi 200.

```{py-exercise}
#| label: pde-8-bilde
#| caption: Velg tidssteg til en animasjon
#| task: Første bilde har nummer 0 og viser tidssteg 0. Fullfør bilde(k, hopp) som returnerer tidssteget til bilde nummer k når det er hopp tidssteg mellom to bilder. Returner et heltall. For eksempel skal bilde(2, 100) gi 200.
#| show-test-hints: true
def bilde(k, hopp):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 0)(bilde(0, 100)), "Tell hvor mange hopp som er gjort siden bilde 0."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 200)(bilde(2, 100)), "Sjekk verdien av bilde(2, 100)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 12)(bilde(3, 4)), "Sjekk verdien av bilde(3, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 5)(bilde(5, 1)), "Sjekk verdien av bilde(5, 1)."

## RIGHT ##
def bilde(k, hopp):
    return k*hopp

## WRONG ##
def bilde(k, hopp):
    return k+hopp
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Velg tidspunkt

Listen `u` har én rad med temperaturer for hvert lagret tidspunkt, med starttidspunktet først. Koden henter temperaturen i posisjon `p` ved start. Endre den til å returnere ett tall, temperaturen ved det valgte tidssteget `steg` i posisjon `p`. Indeksene starter på null. For eksempel skal `temperatur([[1, 2, 3], [4, 5, 6]], 1, 1)` gi 5.

```{py-exercise}
#| label: pde-8-temperatur
#| caption: Velg tidspunkt
#| task: Listen u har én rad med temperaturer for hvert lagret tidspunkt, med starttidspunktet først. Koden henter temperaturen i posisjon p ved start. Endre den til å returnere ett tall, temperaturen ved det valgte tidssteget steg i posisjon p. Indeksene starter på null. For eksempel skal temperatur([[1, 2, 3], [4, 5, 6]], 1, 1) gi 5.
#| show-test-hints: true
def temperatur(u, steg, p):
    return u[0][p]

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(temperatur([[1, 2], [3, 4]], 1, 0)), "Den første indeksen velger tidspunktet."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (7)) < 1e-8)(temperatur([[3, 7], [9, 2]], 0, 1)), "Sjekk verdien av temperatur([[3, 7], [9, 2]], 0, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(temperatur([[1], [2], [4]], 2, 0)), "Sjekk verdien av temperatur([[1], [2], [4]], 2, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(temperatur([[.5]],0,0)), "temperatur([[.5]],0,0) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(temperatur([[1, 2, 3], [4, 5, 6]], 1, 1)), "temperatur([[1, 2, 3], [4, 5, 6]], 1, 1) skal gi 5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1.5)) < 1e-8)(temperatur([[2, 3], [0, -1.5]], 1, 1)), "Temperaturen du henter fra listen, kan også være negativ."

## RIGHT ##
def temperatur(u, steg, p):
    return u[steg][p]

## WRONG ##
def temperatur(u, steg, p):
    return u[0][p]
```

#### 5. Velg tidssteg til bildene

Startkoden gir indeksene fra 0 til $n-1$ for de $n$ lagrede tidspunktene, inkludert starten. Endre den til å returnere en liste med heltall som starter på 0 og øker med `hopp` om gangen. Alle verdier skal være mindre enn `n`. Både n og hopp er positive heltall. Bruk gjerne `range(start, stopp, steg)`. Grensen `stopp` er ikke med. For eksempel skal `rammer(7, 3)` gi listen `[0, 3, 6]`.

```{py-exercise}
#| label: pde-8-rammer
#| caption: Velg tidssteg til bildene
#| task: Startkoden gir indeksene fra 0 til n-1 for de n lagrede tidspunktene, inkludert starten. Endre den til å returnere en liste med heltall som starter på 0 og øker med hopp om gangen. Alle verdier skal være mindre enn n. Både n og hopp er positive heltall. Bruk gjerne range(start, stopp, steg). Grensen stopp er ikke med. For eksempel skal rammer(7, 3) gi listen [0, 3, 6].
#| show-test-hints: true
def rammer(n, hopp):
    return list(range(n))

## TESTS ##
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 3 and all(isinstance(x, __import__("numbers").Integral) and not isinstance(x, bool) and x == y for x, y in zip(resultat, (0, 3, 6))))(rammer(7, 3)), "Sjekk både steglengden og den øvre grensen i range."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Integral) and not isinstance(x, bool) and x == y for x, y in zip(resultat, (0, 3))))(rammer(6, 3)), "Sjekk verdien av rammer(6, 3)."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 1 and all(isinstance(x, __import__("numbers").Integral) and not isinstance(x, bool) and x == y for x, y in zip(resultat, (0,))))(rammer(1, 5)), "Sjekk verdien av rammer(1, 5)."
assert (lambda resultat: isinstance(resultat, list) and len(resultat) == 4 and all(isinstance(x, __import__("numbers").Integral) and not isinstance(x, bool) and x == y for x, y in zip(resultat, (0, 1, 2, 3))))(rammer(4, 1)), "Sjekk verdien av rammer(4, 1)."

## RIGHT ##
def rammer(n, hopp):
    return list(range(0, n, hopp))

## WRONG ##
def rammer(n, hopp):
    return list(range(n))
```

### 6. Feilsøking – kanten som blir kald {#feilsoking}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

En plate dekker enhetskvadratet. Temperaturen er $u(x,y,0)=xy$, og vi holder temperaturen fast langs hele kanten. Siden $u_{xx}+u_{yy}=0$, skal temperaturen ikke endre seg når vi løser $u_t=u_{xx}+u_{yy}$.

Her går $x$ langs kolonnene igjen, som i [2.2](pde-02-grid.qmd#pde-2-2). Raden med indeks 0 svarer til $y=0$ og den siste til $y=1$. Bruk $u=xy$ til å forutsi verdiene i `u[5, 5]` og `u[-1, 5]` etter ett steg før du kjører koden.

Sammenlign tallene etter ett og etter 50 tidssteg. Hvor oppstår den første feilen? Rett koden slik at både temperaturen i midten og temperaturen midt på øvre kant holder seg på startverdiene. Største endring skal være under $10^{-10}$.

```{pyodide-python}
#| label: debug-pde-8
#| task: Undersøk om temperaturene på kanten og i midten holder seg konstante. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 8. Startkoden har én feil.
def plate_endring(steg):
    import numpy as np

    x = y = np.linspace(0, 1, 11)
    # Her går x langs kolonnene og y langs radene.
    X, Y = np.meshgrid(x, y, indexing="xy")
    u = X * Y
    dx = x[1] - x[0]
    dt = 0.2 * dx**2
    r = dt / dx**2
    for n in range(steg):
        ny = np.zeros_like(u)
        naboer = u[1:-1, :-2] + u[1:-1, 2:] + u[:-2, 1:-1] + u[2:, 1:-1]
        ny[1:-1, 1:-1] = u[1:-1, 1:-1] + r*(naboer - 4*u[1:-1, 1:-1])
        u = ny
    print("Midten og øvre kant:", u[5, 5], u[-1, 5])
    return np.max(np.abs(u - X*Y))

print("Største endring:", plate_endring(1))
```
