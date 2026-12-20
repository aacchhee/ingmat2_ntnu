I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Mellomrom

Fullfør `mellomrom(antall_punkter)`. Vi har minst to målepunkter og tar med begge ender av staven. Returner antall mellomrom mellom punktene.

```{py-exercise}
#| label: pde-g24-grid-mellomrom
#| caption: Mellomrom
#| task: "Fullfør mellomrom(antall_punkter). Vi har minst to målepunkter og tar med begge ender av staven. Returner antall mellomrom mellom punktene."
#| show-test-hints: true
def mellomrom(antall_punkter):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(mellomrom(5)), "Tegn to punkter og tell mellomrommene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(mellomrom(2)), "Sjekk verdien av mellomrom(2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (8)) < 1e-8)(mellomrom(9)), "Sjekk verdien av mellomrom(9)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (10)) < 1e-8)(mellomrom(11)), "Sjekk verdien av mellomrom(11)."

## RIGHT ##
def mellomrom(antall_punkter):
    return antall_punkter-1

## WRONG ##
def mellomrom(antall_punkter):
    return antall_punkter
```

#### 2. Avstand

Fullfør `avstand(L, antall_punkter)`. Vi fordeler minst to punkter jevnt på en stav med lengde $L$. Begge ender er med. Returner avstanden mellom naboer.

```{py-exercise}
#| label: pde-g24-grid-avstand
#| caption: Avstand
#| task: "Fullfør avstand(L, antall_punkter). Vi fordeler minst to punkter jevnt på en stav med lengde $L$. Begge ender er med. Returner avstanden mellom naboer."
#| show-test-hints: true
def avstand(L, antall_punkter):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(avstand(4, 5)), "Hvor mange like lange biter deler fem punkter staven i?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(avstand(1, 2)), "Sjekk verdien av avstand(1, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(avstand(4, 9)), "Sjekk verdien av avstand(4, 9)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(avstand(10, 3)), "Sjekk verdien av avstand(10, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1/3)) < 1e-8)(avstand(1, 4)), "Behold alle desimalene når du deler én centimeter i tre."

## RIGHT ##
def avstand(L, antall_punkter):
    return L/(antall_punkter-1)

## WRONG ##
def avstand(L, antall_punkter):
    return L/antall_punkter
```

#### 3. Stigning på ett intervall

Fullfør `stigning(V, H, h)`. Temperaturen er $V$ til venstre og $H$ til høyre. Avstanden mellom punktene er $h>0$. Returner endringen fra venstre mot høyre per lengdeenhet.

```{py-exercise}
#| label: pde-g24-grid-stigning
#| caption: Stigning på ett intervall
#| task: "Fullfør stigning(V, H, h). Temperaturen er $V$ til venstre og $H$ til høyre. Avstanden mellom punktene er $h>0$. Returner endringen fra venstre mot høyre per lengdeenhet."
#| show-test-hints: true
def stigning(V, H, h):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-30.0)) < 1e-8)(stigning(60, 30, 1)), "Fallende temperatur gir negativ stigning."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(stigning(2, 8, 3)), "Sjekk verdien av stigning(2, 8, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(stigning(5, 5, 2)), "Sjekk verdien av stigning(5, 5, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(stigning(1, 2, 0.5)), "Sjekk verdien av stigning(1, 2, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(stigning(1, 2, 2)), "Selv en hel grads endring kan gi et stigningstall mellom 0 og 1."

## RIGHT ##
def stigning(V, H, h):
    return (H-V)/h

## WRONG ##
def stigning(V, H, h):
    return (V-H)/h
```

#### 4. To mellomrom

Rett `midt(V, H, h)`. Nå er det ett punkt midt mellom temperaturene $V$ og $H$. Avstanden fra midten til hver nabo er $h>0$. Rett nevneren i anslaget for stigningen i midten.

```{py-exercise}
#| label: pde-g24-grid-midt
#| caption: To mellomrom
#| task: "Rett midt(V, H, h). Nå er det ett punkt midt mellom temperaturene $V$ og $H$. Avstanden fra midten til hver nabo er $h>0$. Rett nevneren i anslaget for stigningen i midten."
#| show-test-hints: true
def midt(V, H, h):
    return (H-V)/h

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-20.0)) < 1e-8)(midt(60, 20, 1)), "Bruk hele avstanden fra den ene naboen til den andre."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(midt(2, 10, 2)), "Sjekk verdien av midt(2, 10, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(midt(4, 4, 1)), "Sjekk verdien av midt(4, 4, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(midt(3, 6, 0.5)), "Sjekk verdien av midt(3, 6, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(midt(2, 1, 1)), "Temperaturen faller med én grad over to intervaller."

## RIGHT ##
def midt(V, H, h):
    return (H-V)/(2*h)

## WRONG ##
def midt(V, H, h):
    return (H-V)/h
```

#### 5. Andrederivert

Rett `andre(V, M, H, h)`. Koden virker bare for avstand 1. Rett den slik at den anslår den andrederiverte i midten for positiv naboavstand $h$. Verdiene er gitt fra venstre til høyre.

```{py-exercise}
#| label: pde-g24-grid-andre
#| caption: Andrederivert
#| task: "Rett andre(V, M, H, h). Koden virker bare for avstand 1. Rett den slik at den anslår den andrederiverte i midten for positiv naboavstand $h$. Verdiene er gitt fra venstre til høyre."
#| show-test-hints: true
def andre(V, M, H, h):
    return (V-2*M+H)/h

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-16.0)) < 1e-8)(andre(1, 3, 1, 0.5)), "Hvor mange ganger deler vi på h når vi finner endring i stigning?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.25)) < 1e-8)(andre(3, 1, 4, 2)), "Sjekk verdien av andre(3, 1, 4, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(andre(1, 2, 3, 1)), "Sjekk verdien av andre(1, 2, 3, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.3333333333333333)) < 1e-8)(andre(1, 0, 2, 3)), "Sjekk verdien av andre(1, 0, 2, 3)."

## RIGHT ##
def andre(V, M, H, h):
    return (V-2*M+H)/h**2

## WRONG ##
def andre(V, M, H, h):
    return (V-2*M+H)/h
```

### 6. Feilsøking – Samme kurve på tre gitter {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Kurven er $u(x)=x^2$. Vi anslår den andrederiverte ved $x=1$. Svaret skal være 2 for alle tre avstandene. Finn ut hvorfor det første forsøket virker og de to andre gir feil svar. Etter rettingen kan du endre kurven til $u(x)=x^4$. Da skal anslagene nærme seg $u''(1)=12$.

```{pyodide-python}
#| label: debug-g24-grid
#| task: "Kurven er $u(x)=x^2$. Vi anslår den andrederiverte ved $x=1$. Svaret skal være 2 for alle tre avstandene. Finn ut hvorfor det første forsøket virker og de to andre gir feil svar. Etter rettingen kan du endre kurven til $u(x)=x^4$. Da skal anslagene nærme seg $u''(1)=12$. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
def andregrad(x):
    return x**2

x = 1
for h in [1, 0.5, 0.25]:
    venstre = andregrad(x-h)
    midtverdi = andregrad(x)
    hoyre = andregrad(x+h)
    verdi = (venstre - 2*midtverdi + hoyre)/h
    print(h, verdi)
```
