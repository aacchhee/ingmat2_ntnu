### Fra kontinuerlige til diskrete verdier

Hva med de partiellderiverte? Hvordan skal vi finne dem dersom vi bare vet noen funksjonsverdier $f(x_j, y_i)$?

### Tilnærming av den deriverte

Fra ProgNumSikk (PNS) kjenner vi tre måter å tilnærme den deriverte $f'(x)$ på når $h>0$ er et lite steg.

1. Forlengs differanser

$$
f'(x) \approx \frac{f(x+h)-f(x)}{h}
$$

2. Baklengs differanser

$$
f'(x) \approx \frac{f(x)-f(x-h)}{h}
$$

3. Sentrale differanser

$$
f'(x) \approx \frac{f(x+h)-f(x-h)}{2h}
$$

Vi kan bruke de samme formlene når vi bare kjenner funksjonsverdiene $f(x_i)$ i punkter med fast avstand $h$.

1. Forlengs differanser

$$
f'(x_i) \approx \frac{f(x_{i+1})-f(x_i)}{h}
$$

2. Baklengs differanser

$$
f'(x_i) \approx \frac{f(x_i)-f(x_{i-1})}{h}
$$

3. Sentrale differanser

$$
f'(x_i) \approx \frac{f(x_{i+1})-f(x_{i-1})}{2h}
$$

Her er $x_{i+1}=x_i+h$. En sentral differanse krever at vi har en nabo på hver side av $x_i$. I det første punktet kan vi bruke en forlengs differanse, og i det siste kan vi bruke en baklengs differanse.

### Fra én rad til tre differanser

Ta en rad med fire tall, `f = np.array([2, 5, 9, 10])`. I `f[start:stopp]` er `start` med, og vi stopper rett før `stopp`. Indeksen `-1` viser til siste tall.

- `f[1:]` gir `[5, 9, 10]`, fra indeks 1 og ut raden.
- `f[:-1]` gir `[2, 5, 9]`, fra starten til rett før det siste tallet.
- `f[1:-1]` gir de to indre verdiene `[5, 9]`.

NumPy trekker fra tall på samme plass. Dermed gir `f[1:] - f[:-1]` differansene `[5-2, 9-5, 10-9]`, altså `[3, 4, 1]`.

### Oppgave om differanseformler

Hvilken differanse får vi når vi tegner resultatet ved venstre endepunkt i hvert intervall? Bytt bare `x[:-1]` med `x[1:]` i `plt.plot`. Hvilken metode får vi nå?

```{.pyodide-python}
#| label: pde-grid-difference-formulas
import numpy as np
import matplotlib.pyplot as plt
plt.figure(figsize=(6,4))
# lag 100 punkter mellom 0 og 1 langs x-aksen
x = np.linspace(0,1,100)
# vi regner f(x) på alle punktene
f = np.sin(np.pi * x)
# vi lager df hvor df[i] = f[i+1]-f[i]
# funksjonen np.diff() kan også brukes
df = f[1:] - f[:-1]
# vi lager dx hvor dx[i] = x[i+1] - x[i]
# (akkurat her så kommer alle elementene til å være h)
dx = x[1:] - x[:-1]
# vi lager den deriverte, dvs. g[i] = df[i]/dx[i]
g = df / dx
# vi har kun 99 punkter siden np.diff(f) må stoppe utregningen for df[i] = f[i+1] - f[i] ved i=98.
plt.plot(x[:-1],g)
plt.xlabel('$x$')
plt.ylabel("Approksimasjon til $f'(x)$")
plt.show()
```
