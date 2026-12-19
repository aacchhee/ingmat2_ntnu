I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Temperaturene rundt midten

Fullfør `forskjell(V, M, H)`. Du får tre naboverdier fra venstre mot høyre. Returner uttrykket $V-2M+H$ som brukes i varmesteget.

```{py-exercise}
#| label: pde-g24-rod-forskjell
#| caption: Temperaturene rundt midten
#| task: "Fullfør forskjell(V, M, H). Du får tre naboverdier fra venstre mot høyre. Returner uttrykket $V-2M+H$ som brukes i varmesteget."
#| show-test-hints: true
def forskjell(V, M, H):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-120)) < 1e-8)(forskjell(20, 80, 20)), "Med 80 °C i midten og 20 °C på hver side skal uttrykket bli negativt."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (10.5)) < 1e-8)(forskjell(35, 22.5, 20.5)), "Behold desimalene i forskjell(35, 22.5, 20.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(forskjell(20, 20, 20)), "Ved jevn temperatur skal uttrykket bli null."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (40)) < 1e-8)(forskjell(60, 20, 20)), "Sjekk verdien av forskjell(60, 20, 20)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6)) < 1e-8)(forskjell(5, 1, 3)), "Sjekk verdien av forskjell(5, 1, 3)."

## RIGHT ##
def forskjell(V, M, H):
    return V-2*M+H

## WRONG ##
def forskjell(V, M, H):
    return V-M+H
```

#### 2. Vekten til en nabo

Fullfør `vekt(kappa, dt, h)`. Returner nabovekten $r=\kappa\Delta t/h^2$. Her er `kappa` temperaturledningstallet i cm²/s, `dt` tidssteget i sekunder og $h>0$ avstanden i cm.

```{py-exercise}
#| label: pde-g24-rod-vekt
#| caption: Vekten til en nabo
#| task: "Fullfør vekt(kappa, dt, h). Returner nabovekten r=κΔt/h². Her er kappa temperaturledningstallet i cm²/s, dt tidssteget i sekunder og $h>0$ avstanden i cm."
#| show-test-hints: true
def vekt(kappa, dt, h):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(vekt(1, 1, 2)), "Avstanden står i andre potens i nevneren."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(vekt(0.25, 1, 1)), "Sjekk verdien av vekt(0.25, 1, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.8)) < 1e-8)(vekt(2, 0.1, 0.5)), "Sjekk verdien av vekt(2, 0.1, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0125)) < 1e-8)(vekt(1, 0.2, 4)), "Sjekk verdien av vekt(1, 0.2, 4)."

## RIGHT ##
def vekt(kappa, dt, h):
    return kappa*dt/h**2

## WRONG ##
def vekt(kappa, dt, h):
    return kappa*dt/h
```

#### 3. En ny temperatur

Fullfør `ny(M, r, endring)`. Her er `endring` allerede beregnet som $V-2M+H$. Returner temperaturen ett steg senere når midtverdien er $M$ og nabovekten er $r$.

```{py-exercise}
#| label: pde-g24-rod-ny
#| caption: En ny temperatur
#| task: "Fullfør ny(M, r, endring). Her er endring allerede beregnet som $V-2M+H$. Returner temperaturen ett steg senere når midtverdien er $M$ og nabovekten er $r$."
#| show-test-hints: true
def ny(M, r, endring):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (30.0)) < 1e-8)(ny(20, 0.25, 40)), "Start med temperaturen ved begynnelsen av steget."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (50.0)) < 1e-8)(ny(80, 0.25, -120)), "Sjekk verdien av ny(80, 0.25, -120)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (10.0)) < 1e-8)(ny(10, 0.2, 0)), "Sjekk verdien av ny(10, 0.2, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(ny(0, 0.5, 10)), "Sjekk verdien av ny(0, 0.5, 10)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (22.5)) < 1e-8)(ny(20, 0.25, 10)), "Sammenlign med midten av staven etter to sekunder i tabellen fra uke 1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1.5)) < 1e-8)(ny(-2, 0.25, 2)), "En temperatur under null kan fortsatt være negativ etter en liten økning."

## RIGHT ##
def ny(M, r, endring):
    return M+r*endring

## WRONG ##
def ny(M, r, endring):
    return r*endring
```

#### 4. Midtvekten

Rett `midtvekt(r)`. Begge naboer har vekt $r$. Den siste vekten i koden er feil. Returner vekten til midtpunktet slik at de tre vektene summerer seg til 1.

```{py-exercise}
#| label: pde-g24-rod-midtvekt
#| caption: Midtvekten
#| task: "Rett midtvekt(r). Begge naboer har vekt $r$. Den siste vekten i koden er feil. Returner vekten til midtpunktet slik at de tre vektene summerer seg til 1."
#| show-test-hints: true
def midtvekt(r):
    return 1-r

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(midtvekt(0.25)), "Det er to naboer med hver sin vekt."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(midtvekt(0.5)), "Sjekk verdien av midtvekt(0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.8)) < 1e-8)(midtvekt(0.1)), "Sjekk verdien av midtvekt(0.1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(midtvekt(0)), "Sjekk verdien av midtvekt(0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(midtvekt(0.75)), "Når nabovekten overstiger 0,5, må midtvekten bli negativ."

## RIGHT ##
def midtvekt(r):
    return 1-2*r

## WRONG ##
def midtvekt(r):
    return 1-r
```

#### 5. Trygt tidssteg

Rett `grense(h, kappa)`. Programmet mangler en faktor. Returner det største tidssteget i sekunder som gir en nabovekt på høyst 0,5. Avstanden $h$ måles i cm og temperaturledningstallet $\kappa>0$ i cm²/s.

```{py-exercise}
#| label: pde-g24-rod-grense
#| caption: Trygt tidssteg
#| task: "Rett grense(h, kappa). Programmet mangler en faktor. Returner det største tidssteget i sekunder som gir en nabovekt på høyst 0,5. Avstanden $h$ måles i cm og temperaturledningstallet κ>0 i cm²/s."
#| show-test-hints: true
def grense(h, kappa):
    return h**2/kappa

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(grense(1, 0.25)), "Ved grensen skal nabovekten bli en halv."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(grense(2, 1)), "Sjekk verdien av grense(2, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(grense(0.5, 0.5)), "Sjekk verdien av grense(0.5, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.25)) < 1e-8)(grense(3, 2)), "Sjekk verdien av grense(3, 2)."

## RIGHT ##
def grense(h, kappa):
    return h**2/(2*kappa)

## WRONG ##
def grense(h, kappa):
    return h**2/kappa
```

### 6. Feilsøking – En skjev temperaturprofil {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi starter med en symmetrisk varm flekk. Begge ender holdes ved 20 grader og nabovekten er 0,25. Etter ett steg skal begge naboene til midten ha samme temperatur. Finn ut hvorfor den ene blir varmere, og rett programmet. Kjør også med 60 grader i midten.

```{pyodide-python}
#| label: debug-g24-rod
#| task: "Vi starter med en symmetrisk varm flekk. Begge ender holdes ved 20 grader og nabovekten er 0,25. Etter ett steg skal begge naboene til midten ha samme temperatur. Finn ut hvorfor den ene blir varmere, og rett programmet. Kjør også med 60 grader i midten. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
u = [20, 20, 80, 20, 20]
neste = u.copy()
for i in range(1, 4):
    neste[i] = u[i] + 0.25*(neste[i-1]-2*u[i]+u[i+1])
print(neste)
```
