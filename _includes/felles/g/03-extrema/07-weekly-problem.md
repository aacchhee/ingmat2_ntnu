### Sykkelveien · Hvor bør vi måle tettere? {#bike-minimum}

Langs kanten av en sykkelvei har vi målt høyden for hver meter. Målingene i koden er simulerte og avrundet til nærmeste millimeter. En ingeniør foreslår en glatt modell for høyden i millimeter når $x$ er avstanden i meter,

$$
H(x)=1000+5(x-1{,}8)^2,\qquad 0\le x\le 4.
$$

#### 1. Finn bunnen

Hvor har modellen sitt minimum? Hvilket av de fem merkene ligger lavest ifølge målingene?

#### 2. Sammenlign modellen med målingene

Sjekk hvor godt modellen passer til målingene. Hva betyr et positivt avvik her?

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

Hvilket merke gir størst absolutt avvik? Kan avrunding til nærmeste millimeter alene forklare avviket?

#### 3. Planlegg neste måling

Kommunen vil måle på nytt ved 1,6 m, 1,8 m og 2,0 m. Behold de fem målingene. Lag en ny tallrekke med de tre avstandene nederst i koden. Bruk desimalpunktum i Python, for eksempel `1.6`. Regn ut høydene i modellen for de nye avstandene. Sammenlign høydene før og etter avrunding til nærmeste millimeter. Hva vil du anbefale kommunen å gjøre?

[Tilbake til fagstoffet · Minste verdi på et intervall](#one-variable)
