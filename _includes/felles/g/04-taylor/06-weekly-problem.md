### Sykkelveien · Hvor langt holder en rett linje? {#bike-error}

I [forrige ukes målinger](felles-03-extrema.qmd#bike-minimum) lette vi etter bunnen av sykkelveien. Nå vil vi vite hvor langt vi kan følge den vannrette tangenten der før den avviker fra modellen med mer enn én millimeter.

For å måle avviket setter vi en vannrett laserstråle én meter over tangenten. I bunnen er avstanden opp til strålen 1000 mm. Når veien stiger, blir denne avstanden mindre.

#### 1. Finn grensen på papir

Nå måler vi vannrett avstand fra bunnen i stedet for fra det første merket. Hvordan henger [restleddet](#taylor-error) for tangenten sammen med avstanden opp til strålen?

```{.math-exercise}
#| label: felles-taylor-bike-laser-limit
#| vars: s
#| field-labels: Avstand til laserstrålen i millimeter, Avstand fra bunnen i meter
#| partial-credit: true
La $s$ være vannrett avstand i meter mot høyre fra bunnen av en sykkelvei.
Modellen gir veihøyden $1000+5s^2$ mm. En vannrett laserstråle ligger 2000 mm over samme referansenivå.
Skriv den loddrette avstanden fra veien opp til strålen som et uttrykk i $s$.
$d(s)=$ __[1000-5*s**2] mm
Hvor langt fra bunnen er det akkurat 999 mm opp til strålen? Svar eksakt. Du kan skrive `sqrt(3)` for $\sqrt{3}$.
$s=$ _[sqrt(1/5)] m
```

#### 2. Undersøk avstanden til laserstrålen

```{.math-exercise}
#| label: felles-taylor-bike-laser-interval
#| field-labels: Siste avstand med minst 999 mm klaring, Første avstand med under 999 mm klaring
#| partial-credit: true
En sykkelvei har høyde $1000+5s^2$ mm. Her er $s$ vannrett avstand i meter mot høyre fra bunnen.
En laserstråle ligger 2000 mm over samme referansenivå. Vi måler ved $s=0$, $0{,}2$, $0{,}4$, $0{,}5$ og $1$ m.
Ved hvilket av disse punktene er det for siste gang minst 999 mm opp til strålen? $s=$ _[2/5] m
Ved hvilket punkt er det for første gang mindre enn 999 mm opp til strålen? $s=$ _[1/2] m
```

Kontroller de to målepunktene i Python. Hvordan kan du bruke raden med restleddene til å se hvor grensen passeres?

```{.pyodide-python}
#| label: felles-taylor-bike-error
#| task: "En laser ligger 2000 mm over referansenivået. Sammenlign modellen 1000 + 5*s**2 mm med tangenten ved s = 0. Finn hvor avstanden opp til laseren blir mindre enn 999 mm for s i meter mot høyre. Vurder hva modellen sier om den faktiske veien."
#| feedback-policy: measurement-study
import numpy as np

s = np.array([0, 0.2, 0.4, 0.5, 1])
modell = 1000 + 5*s**2
tangent = 1000
print("Avstand (m):", s)
print("Restledd (mm):", np.round(modell - tangent, 2))
print("Til laseren (mm):", np.round(2000 - modell, 2))
```

Bytt ut `0.5` med `0.45`. På hvilken side av grensen ligger det nye punktet? Sammenlign med svaret ditt fra papir.

#### 3. Vurder hva modellen kan fortelle

En kollega mener at dere nå vet nøyaktig hvor langt fra bunnen målebåndet vil vise 999 mm på sykkelveien. Er du enig? Hva ville du ha målt for å undersøke påstanden?

[Tilbake til fagstoffet · Restledd og feil](#taylor-error)
