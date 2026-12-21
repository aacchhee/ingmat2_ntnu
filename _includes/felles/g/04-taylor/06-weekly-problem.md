### Sykkelveien · Hvor langt holder en rett linje? {#bike-error}

Bunnen i [modellen for sykkelveien](felles-03-extrema.qmd#bike-minimum) ligger 1000 mm over referansenivået. Der er stigningen null, så tangenten er vannrett. Vi stiller inn en vannrett laserstråle 1000 mm høyere, altså 2000 mm over referansenivået.

#### 1. Finn grensen på papir

Hvor langt kan du gå fra bunnen før avstanden opp til strålen ifølge modellen blir mindre enn 999 mm?

La $s$ være avstanden i meter fra bunnen mot høyre. Modellen gir høyden $1000+5s^2$ mm. Hvordan henger restleddet sammen med avstanden opp til laserstrålen? Prøv å finne grensen for $s$ på papir først.

#### 2. Undersøk avstanden til laserstrålen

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

Hvilke to avstander i tabellen ligger på hver sin side av grensen? Bytt ut `0.5` med `0.45` og sammenlign med svaret ditt fra papir.

#### 3. Vurder hva modellen kan fortelle

En kollega mener at dere nå vet nøyaktig hvor langt fra bunnen målebåndet vil vise 999 mm på sykkelveien. Er du enig? Hva ville du ha målt for å undersøke påstanden?

[Tilbake til fagstoffet · Restledd og feil](#taylor-error)
