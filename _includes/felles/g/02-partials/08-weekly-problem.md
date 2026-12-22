### Sykkelveien · Hvilken vei renner vannet? {#bike-slopes}

I [uke 1](felles-01-surfaces.qmd#bike-readings) fant vi det laveste merket langs kanten av sykkelveien. Nå vil vi bruke fallet mellom merkene til å forklare hvor regnvannet samler seg. Vi ser bare på vann som renner langs kanten.

#### 1. Forutsi retningen

```{.math-exercise}
#| label: felles-partials-bike-height-changes
#| partial-credit: true
#| field-labels: Høydeendring første meter, Høydeendring siste meter
Langs en sykkelvei er det ett merke for hver meter fra $x=0$ til $x=4$ m. De fem simulerte høydene er 1016, 1004, 1000, 1007 og 1024 mm i denne rekkefølgen.
Gå i retning av økende $x$. Finn høydeendringen med fortegn på den første og den siste meteren.
Fra 0 til 1 m _[-12] mm
Fra 3 til 4 m _[17] mm
```

Hva forteller fortegnene om hvilken vei vannet renner på hver side av søkket?

#### 2. Finn stigningen mellom merkene

For hvert par av nabomerker deler vi høydeendringen i millimeter på den vannrette avstanden i meter. Da får vi gjennomsnittlig stigning i mm/m.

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

Tenk deg at ny asfalt løfter det midterste merket med 5 mm. Hvilke to stigningstall vil endre seg? Bytt 1000 med 1005 i `h` og sammenlign med de første stigningstallene.

```{.math-exercise}
#| label: felles-partials-bike-drainage
#| partial-credit: true
#| field-labels: Stigning fra én til to meter, Stigning fra to til tre meter, Avstand til bunnen
Langs kanten av en sykkelvei står fem merker med én meters vannrett avstand. Det første står ved $x=0$ m. Etter asfaltering er høydene 1016, 1004, 1005, 1007 og 1024 mm i denne rekkefølgen. Kanten følger en rett linje mellom hvert par av nabomerker.
Finn stigningen med fortegn på hver side av merket ved 2 m.
Fra 1 til 2 m _[1] mm/m
Fra 2 til 3 m _[2] mm/m
Hvor langt fra start ligger bunnen av søkket nå? _[1] m
```

Mellom merkene kan sykkelveien være buet. I [uke 3](felles-03-extrema.qmd#bike-minimum) går vi tilbake til målingene før asfalteringen og bruker en glatt kurve for å undersøke hvor vi bør måle tettere.

[Tilbake til fagstoffet · Gjennomsnittlig stigning](#east-profile)
