I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Slipp fra ro

Fullfør `forste(V, H)`. Her er $\nu=1$, så bølgen går ett mellomrom per tidssteg. Returner første utslag i midten når starthastigheten er null og naboverdiene ved start er $V$ og $H$.

```{py-exercise}
#| label: pde-g24-string-forste
#| caption: Slipp fra ro
#| task: "Fullfør forste(V, H). Her er ν=1, så bølgen går ett mellomrom per tidssteg. Returner første utslag i midten når starthastigheten er null og naboverdiene ved start er $V$ og $H$."
#| show-test-hints: true
def forste(V, H):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(forste(2, 0)), "Midtverdien i første steg er gjennomsnittet av naboene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(forste(1, 1)), "Sjekk verdien av forste(1, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(forste(-2, 4)), "Sjekk verdien av forste(-2, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(forste(0, 0)), "Sjekk verdien av forste(0, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(forste(1, 0)), "Et gjennomsnitt kan ligge mellom to heltall. Bruk vanlig divisjon."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(forste(-1, 0)), "Når den ene naboen ligger under null og den andre på null, skal utslaget være negativt."

## RIGHT ##
def forste(V, H):
    return (V+H)/2

## WRONG ##
def forste(V, H):
    return V+H
```

#### 2. Neste utslag

Fullfør `neste(V, H, F)`. Bruk fortsatt $\nu=1$. Returner neste utslag med formelen $N=V+H-F$. Her er $V$ og $H$ naboene nå og $F$ utslaget i midten ved forrige tidspunkt.

```{py-exercise}
#| label: pde-g24-string-neste
#| caption: Neste utslag
#| task: "Fullfør neste(V, H, F). Bruk fortsatt ν=1. Returner neste utslag med formelen $N=V+H-F$. Her er $V$ og $H$ naboene nå og $F$ utslaget i midten ved forrige tidspunkt."
#| show-test-hints: true
def neste(V, H, F):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-2)) < 1e-8)(neste(0, 0, 2)), "Når begge naboene er null, skal svaret være motsatt av forrige utslag."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(neste(1, 2, 1)), "Sjekk verdien av neste(1, 2, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(neste(-1, 0, -2)), "Sjekk verdien av neste(-1, 0, -2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(neste(2, 1, 0)), "Sjekk verdien av neste(2, 1, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(neste(0.5, 1, 2)), "Husk å ta med hele utslaget, også delene av en centimeter."

## RIGHT ##
def neste(V, H, F):
    return V+H-F

## WRONG ##
def neste(V, H, F):
    return V+H+F
```

#### 3. Til enden

Fullfør `reisetid(x, L, c)`. En bølge går fra punktet $x$ mot høyre ende ved $L$. Vi måler $x$ og $L$ i meter og bølgefarten $c>0$ i m/s. Returner tiden i sekunder til bølgen når enden.

```{py-exercise}
#| label: pde-g24-string-reisetid
#| caption: Til enden
#| task: "Fullfør reisetid(x, L, c). En bølge går fra punktet $x$ mot høyre ende ved $L$. Vi måler $x$ og $L$ i meter og bølgefarten $c>0$ i m/s. Returner tiden i sekunder til bølgen når enden."
#| show-test-hints: true
def reisetid(x, L, c):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(reisetid(5, 10, 1)), "Finn først hvor mange meter bølgen har igjen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(reisetid(3, 10, 2)), "Sjekk verdien av reisetid(3, 10, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(reisetid(0, 10, 2)), "Sjekk verdien av reisetid(0, 10, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(reisetid(1.5, 3, 1)), "Sjekk verdien av reisetid(1.5, 3, 1)."

## RIGHT ##
def reisetid(x, L, c):
    return (L-x)/c

## WRONG ##
def reisetid(x, L, c):
    return L/c
```

#### 4. Tilpass tiden

Rett `tidssteg(h, c)`. Koden gir feil tidssteg. Endre den slik at bølgen flytter seg akkurat én avstand $h$ på ett steg ved positiv bølgefart $c$.

```{py-exercise}
#| label: pde-g24-string-tidssteg
#| caption: Tilpass tiden
#| task: "Rett tidssteg(h, c). Koden gir feil tidssteg. Endre den slik at bølgen flytter seg akkurat én avstand $h$ på ett steg ved positiv bølgefart $c$."
#| show-test-hints: true
def tidssteg(h, c):
    return h*c

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(tidssteg(1, 2)), "Høyere fart betyr at det tar kortere tid å nå naboen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(tidssteg(0.25, 1)), "Sjekk verdien av tidssteg(0.25, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(tidssteg(2, 4)), "Sjekk verdien av tidssteg(2, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6.0)) < 1e-8)(tidssteg(3, 0.5)), "Sjekk verdien av tidssteg(3, 0.5)."

## RIGHT ##
def tidssteg(h, c):
    return h/c

## WRONG ##
def tidssteg(h, c):
    return h*c
```

#### 5. Refleksjon

Rett `tilbake(utslag)`. Koden beholder fortegnet. Returner utslaget til den reflekterte bølgen ved en fast ende når vi ser bort fra demping. Selve endepunktet står alltid i ro.

```{py-exercise}
#| label: pde-g24-string-tilbake
#| caption: Refleksjon
#| task: "Rett tilbake(utslag). Koden beholder fortegnet. Returner utslaget til den reflekterte bølgen ved en fast ende når vi ser bort fra demping. Selve endepunktet står alltid i ro."
#| show-test-hints: true
def tilbake(utslag):
    return utslag

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-2)) < 1e-8)(tilbake(2)), "Hva skjer med en topp som kommer tilbake fra en fast ende?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(tilbake(-1)), "Sjekk verdien av tilbake(-1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(tilbake(0)), "Sjekk verdien av tilbake(0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.25)) < 1e-8)(tilbake(0.25)), "Sjekk verdien av tilbake(0.25)."

## RIGHT ##
def tilbake(utslag):
    return -utslag

## WRONG ##
def tilbake(utslag):
    return utslag
```

### 6. Feilsøking – En streng som ikke svinger tilbake {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Strengen har fem punkter med faste ender. Den starter med en topp på 2 cm i midten og slippes uten starthastighet. De to første bildene er gitt. Her er $\nu=1$, så bølgen går ett mellomrom per tidssteg. Bruk regelen fra fane 6.2. Etter fire steg fra start skal toppen være tilbake i midten med motsatt fortegn. Etter rettingen kan du la løkken gå til og med steg 8. Da skal strengen ha samme form som ved start.

```{pyodide-python}
#| label: debug-g24-string
#| task: "Strengen har fem punkter med faste ender. Den starter med en topp på 2 cm i midten og slippes uten starthastighet. De to første bildene er gitt. Her er ν=1, så bølgen går ett mellomrom per tidssteg. Bruk regelen fra fane 6.2. Etter fire steg fra start skal toppen være tilbake i midten med motsatt fortegn. Etter rettingen kan du la løkken gå til og med steg 8. Da skal strengen ha samme form som ved start. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
forrige = [0, 0, 2, 0, 0]
u = [0, 1, 0, 1, 0]
for j in [2, 3, 4]:
    ny = [0, 0, 0, 0, 0]
    for i in range(1, 4):
        ny[i] = u[i-1] + u[i+1] + forrige[i]
    forrige = u
    u = ny
    print("Steg", j, u)
```
