### Sykkelveien · Hvor ligger dammen? {#bike-readings}

Etter regn blir det stående vann langs kanten av en sykkelvei. Før kommunen legger ny asfalt, vil den vite hvor søkket ligger. Vi setter et merke for hver meter målt vannrett langs kanten og bruker en laser til å måle høydene over et fast referansenivå.

Her er fem **simulerte målinger**, avrundet til nærmeste millimeter.

| Avstand (m) | Høyde (mm) |
|---:|---:|
| 0 | 1016 |
| 1 | 1004 |
| 2 | 1000 |
| 3 | 1007 |
| 4 | 1024 |

#### 1. Les målingene

Hvilket merke ligger lavest? Hvor mye lavere ligger det enn det første?

#### 2. Tegn høydeprofilen

Med `np.array` kan du skrive inn tallene fra måleboka. Første avstand hører sammen med første høyde, andre avstand med andre høyde og så videre. Python teller fra null, så `h[0]` er den første høyden. Hva får du hvis du trekker den fra alle fem?

```{.pyodide-python}
#| label: felles-surfaces-bike-readings
#| task: "Les fem simulerte høyder i mm med én meters mellomrom langs en sykkelvei. Finn laveste merke og høydeforskjellen fra start. Undersøk hva som skjer med grafen når alle høydene øker med 50 mm. Skill måling fra antatt forløp mellom merkene."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4])
h = np.array([1016, 1004, 1000, 1007, 1024])
print("Fra første merke (mm):", h - h[0])
plt.plot(x, h - h[0], "o-")
plt.xlabel("Avstand (m)")
plt.ylabel("Høydeforskjell fra start (mm)")
plt.grid()
plt.show()
```

#### 3. Bytt referansenivå

Legg 50 til alle høydene ved å skrive `h = h + 50` før `print`. Hva endrer seg i figuren? Forklar hvorfor. Hvilken del av grafen viser målinger, og hvilken del har vi lagt til selv?

Ta vare på skissen. Vi følger søkket videre i uke 2, 3 og 4. Du kan også prøve med egne høyder målt med én meters mellomrom.

[Tilbake til fagstoffet · Kurver og målepunkter](#curves)
