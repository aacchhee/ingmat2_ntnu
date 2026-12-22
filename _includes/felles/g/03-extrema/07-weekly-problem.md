### Sykkelveien · Hvor bør vi måle tettere? {#bike-minimum}

I [uke 2](felles-02-partials.qmd#bike-slopes) brukte vi stigningen mellom merkene til å undersøke hvor vannet samler seg langs sykkelveien. Kan bunnen ligge mellom to merker? En ingeniør foreslår en glatt høydekurve som vi kan sammenligne med de fem opprinnelige målingene.

#### 1. Finn bunnen

```{.math-exercise}
#| label: felles-extrema-bike-positions
#| partial-credit: true
#| field-labels: Modellens bunnpunkt i meter fra start, Laveste merke i meter fra start
Langs en sykkelvei måler vi avstanden $x$ i meter fra første merke. Modellen gir høyden $H(x)=1000+5(x-1{,}8)^2$ i millimeter for $0\le x\le 4$.
Ved avstandene $0$, $1$, $2$, $3$ og $4$ m er de simulerte høydene henholdsvis $1016$, $1004$, $1000$, $1007$ og $1024$ mm.
Hvor ligger bunnen ifølge modellen? Bruk punktum i desimaltall.
$x=$ _[9/5] m
Hvor ligger det laveste merket ifølge målingene?
$x=$ _[2] m
```

#### 2. Sammenlign modellen med målingene

Vi finner avviket ved å trekke modellens høyde fra målt høyde ved samme merke. Hva betyr et positivt avvik her?

```{.math-exercise}
#| label: felles-extrema-bike-deviation
#| partial-credit: true
#| field-labels: Avstand til merket i meter, Største absolutte avvik i millimeter
Langs en sykkelvei står det fem merker med én meters mellomrom. Fra $x=0$ til $x=4$ m har vi målt høydene $1016$, $1004$, $1000$, $1007$ og $1024$ mm i den rekkefølgen.
Modellen gir høyden $H(x)=1000+5(x-1{,}8)^2$ i mm når $x$ er avstanden i meter.
Finn merket der forskjellen mellom målt høyde og modell er størst i absoluttverdi. Bruk punktum i desimaltall.
Merket ligger ved $x=$ _[1] m.
Det største absolutte avviket er _[4/5] mm.
```

Sjekk svaret med koden. `abs` gir størrelsen på hvert avvik uten fortegn.

```{.pyodide-python}
#| label: felles-extrema-bike-minimum
#| task: "Sammenlign fem målte høyder i mm med H(x) = 1000 + 5*(x - 1.8)**2 for x fra 0 til 4 m. Finn minimum og tolk avvik og avrunding. Vurder om målinger ved 1.6, 1.8 og 2.0 m med en oppløsning på én mm skiller høydene."
#| feedback-policy: measurement-study
import numpy as np

x = np.array([0, 1, 2, 3, 4])
h = np.array([1016, 1004, 1000, 1007, 1024])
modell = 1000 + 5*(x - 1.8)**2
avvik = h - modell
print("Målt minus modell (mm):", np.round(avvik, 1))
print("Største absolutte avvik (mm):", round(np.max(abs(avvik)), 1))
```

Målingene er avrundet til nærmeste millimeter. Kan avrundingen alene forklare det største avviket? Begrunn svaret.

#### 3. Planlegg neste måling

Kommunen vil måle på nytt ved 1,6 m, 1,8 m og 2,0 m. Behold de fem målingene. Lag en ny tallrekke med de tre avstandene nederst i koden. Bruk desimalpunktum i Python, for eksempel `1.6`. Regn ut høydene i modellen for de nye avstandene. Sammenlign høydene før og etter avrunding til nærmeste millimeter. Hva vil du anbefale kommunen å gjøre?

I [uke 4](felles-04-taylor.qmd#bike-error) undersøker vi hvor langt vi kan gå fra bunnen før høydeforskjellen blir stor nok til å måle med en vannrett laser.

[Tilbake til fagstoffet · Minste verdi på et intervall](#one-variable)
