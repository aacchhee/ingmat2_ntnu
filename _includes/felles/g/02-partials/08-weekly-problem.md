### Sykkelveien · Hvilken vei renner vannet? {#bike-slopes}

Etter regn blir det stående vann langs kanten av sykkelveien. Vi bruker de fem simulerte målingene fra [uke 1](felles-01-surfaces.qmd#bike-readings). Se bare på fallet langs kanten.

#### 1. Forutsi retningen

Hvor mange millimeter endrer høyden seg fra første til andre merke? Hva skjer på den andre siden av dammen?

#### 2. Finn stigningen mellom merkene

`np.diff(h)` trekker hver høyde fra den neste. Gjett hvor mange svar du får fra fem målinger før du kjører koden.

```{.pyodide-python}
#| label: felles-partials-bike-slopes
#| task: "Bruk fem høyder i mm og avstander i m til å finne stigningen på hvert intervall og hvor vannet samler seg langs kanten. Skill gjennomsnitt fra lokal stigning. Undersøk hva som endres når den midterste høyden øker fra 1000 til 1005 mm."
#| feedback-policy: measurement-study
import numpy as np

x = np.array([0, 1, 2, 3, 4])                 # m
h = np.array([1016, 1004, 1000, 1007, 1024])  # mm
stigning = np.diff(h) / np.diff(x)
print("Stigning (mm/m):", stigning)
```

Tegn en pil for hver meter som viser hvilken vei vannet vil renne hvis veien er rett mellom merkene. Hvor møtes pilene? Kan du bruke noen av stigningstallene som stigning **akkurat** i dette punktet? Begrunn svaret.

#### 3. Prøv en annen høyde

Bytt den midterste høyden fra 1000 til 1005. Hvilke to stigningstall endrer seg? Hvor samler vannet seg nå?

[Tilbake til fagstoffet · Gjennomsnittlig stigning](#east-profile)
