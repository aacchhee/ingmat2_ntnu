### Fluks og bevaringslover

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Fluks for Burgers ligning

Skriv `fluks(u)` som returnerer fluksen $f(u)=u^2/2$ i Burgers ligning.

```{py-exercise}
#| label: pde-4-fluks
#| caption: Fluks for Burgers ligning
#| task: Skriv fluks(u) som returnerer fluksen f(u)=u^2/2 i Burgers ligning.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(fluks(-2)), "Fluksen er halvparten av kvadratet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(fluks(0)), "Fluksen er halvparten av kvadratet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(fluks(3)), "Fluksen er halvparten av kvadratet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.125)) < 1e-8)(fluks(0.5)), "Fluksen er halvparten av kvadratet."

## RIGHT ##
def fluks(u):
    return u**2/2

## WRONG ##
def fluks(u):
    return u**2
```

#### 2. Netto endring i mengde

Skriv `endring(inn, ut, dt)` som gir endringen i mengde når det strømmer `inn` enheter inn og `ut` enheter ut per sekund i `dt` sekunder.

```{py-exercise}
#| label: pde-4-endring
#| caption: Netto endring i mengde
#| task: Skriv endring(inn, ut, dt) som gir endringen i mengde når det strømmer inn enheter inn og ut enheter ut per sekund i dt sekunder.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(endring(3, 1, 2)), "Mengden øker når mer strømmer inn enn ut."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-1.5)) < 1e-8)(endring(1, 4, 0.5)), "Mengden øker når mer strømmer inn enn ut."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(endring(2, 2, 3)), "Mengden øker når mer strømmer inn enn ut."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(endring(2, 0, 0)), "Mengden øker når mer strømmer inn enn ut."

## RIGHT ##
def endring(inn, ut, dt):
    return (inn-ut)*dt

## WRONG ##
def endring(inn, ut, dt):
    return (ut-inn)*dt
```

#### 3. En startprofil med sprang

Skriv `sprang(x, v, h)` som gir venstre verdi `v` når $x<0$ og høyre verdi `h` ellers.

```{py-exercise}
#| label: pde-4-sprang
#| caption: En startprofil med sprang
#| task: Skriv sprang(x, v, h) som gir venstre verdi v når x<0 og høyre verdi h ellers.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(sprang(-1, 2, -1)), "Sjekk hvilken side som skal brukes akkurat i null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(sprang(1, 2, -1)), "Sjekk hvilken side som skal brukes akkurat i null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(sprang(0, 4, 5)), "Sjekk hvilken side som skal brukes akkurat i null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(sprang(-0.5, -3, 7)), "Sjekk hvilken side som skal brukes akkurat i null."

## RIGHT ##
def sprang(x, v, h):
    return v if x < 0 else h

## WRONG ##
def sprang(x, v, h):
    return v if x <= 0 else h
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Fra sjokk til fortynning

Koden skiller bare mellom like og ulike tilstander. For Burgers ligning skal du beholde `"konstant"` når verdiene er like, returnere `"sjokk"` når venstre verdi er størst og `"fortynning"` når høyre verdi er størst.

```{py-exercise}
#| label: pde-4-bolge
#| caption: Fra sjokk til fortynning
#| task: Endre funksjonen bolge(v, h). Koden skiller bare mellom like og ulike tilstander. For Burgers ligning skal du beholde "konstant" når verdiene er like, returnere "sjokk" når venstre verdi er størst og "fortynning" når høyre verdi er størst.
#| show-test-hints: true
def bolge(v, h):
    if v == h:
        return "konstant"
    return "sprang"

## TESTS ##
assert (lambda resultat: resultat == 'sjokk')(bolge(1, -1)), "Sammenlign verdiene på hver side av spranget, også når de er negative."
assert (lambda resultat: resultat == 'fortynning')(bolge(-1, 1)), "Sammenlign verdiene på hver side av spranget, også når de er negative."
assert (lambda resultat: resultat == 'konstant')(bolge(2, 2)), "Sammenlign verdiene på hver side av spranget, også når de er negative."
assert (lambda resultat: resultat == 'fortynning')(bolge(-2, -1)), "Sammenlign verdiene på hver side av spranget, også når de er negative."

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

Startkoden bruker fluksen $f(u)=u$. Endre bare fluksfunksjonen til $f(u)=u^2/2$. Behold oppdateringen med naboverdiene `v` og `h` og forholdet `r` mellom tidssteg og romsteg.

```{py-exercise}
#| label: pde-4-steg
#| caption: Bruk fluksen i Burgers ligning
#| task: Endre funksjonen steg(v, h, r). Startkoden bruker fluksen f(u)=u. Endre bare fluksfunksjonen til f(u)=u^2/2. Behold oppdateringen med naboverdiene v og h og forholdet r mellom tidssteg og romsteg.
#| show-test-hints: true
def steg(v, h, r):
    def f(u):
        return u
    return (v+h)/2 - r*(f(h)-f(v))/2

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(steg(-1, 1, 0.5)), "Bruk den nye fluksen på hver nabo før du tar differansen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(steg(0, 4, 0.25)), "Bruk den nye fluksen på hver nabo før du tar differansen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(steg(2, 2, 0.2)), "Bruk den nye fluksen på hver nabo før du tar differansen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2.5)) < 1e-8)(steg(3, 1, 0.25)), "Bruk den nye fluksen på hver nabo før du tar differansen."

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
