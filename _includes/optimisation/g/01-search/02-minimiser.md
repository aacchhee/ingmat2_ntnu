### To bunner

Tenk deg en profil som består av rette linjestykker mellom målepunktene i tabellen. Hvor ligger den laveste bunnen, og hvor lavt ligger den?

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 |
|:--|--:|--:|--:|--:|--:|--:|
| $f(x)$ | 2 | 0 | 1 | 0 | $-1$ | 0 |

Vi tegner profilen med `"o-"` for å se både punktene og linjestykkene. Med `np.argmin` finner vi plassen til den minste verdien i listen. Python teller fra null. Hva skjer med det røde punktet hvis første høyde endres fra 2 til $-2$?

```{.pyodide-python}
#| label: optimisation-search-profile-argmin
import numpy as np
import matplotlib.pyplot as plt

x = [0, 1, 2, 3, 4, 5]
hoyde = [2, 0, 1, 0, -1, 0]
i = np.argmin(hoyde)
print("Lavest ved x =", x[i], "  Høyde =", hoyde[i])

plt.plot(x, hoyde, "o-")
plt.plot(x[i], hoyde[i], "ro")
plt.xlabel("x")
plt.ylabel("Høyde f(x)")
plt.show()
```

I den opprinnelige profilen går det oppover på begge sider av $x=1$. Det er et **lokalt minimumspunkt**. Ved $x=4$ er høyden lavest på hele intervallet. Dette er et **globalt minimumspunkt**. På hvert rett linjestykke ligger høydene mellom høydene i endepunktene, så her var det nok å undersøke punktene i tabellen.

| Spørsmål | Skrivemåte | Svar |
|:--|:--|:--|
| Hvor ligger bunnen? | $\displaystyle\arg\min_{0\le x\le5} f(x)$ | $4$ |
| Hva er den minste verdien? | $\displaystyle\min_{0\le x\le5} f(x)$ | $-1$ |

Tilsvarende finner vi maksimumspunktet ved $x=0$ og maksimalverdien $2$. Husk endepunktene. Flere punkter kan dele samme minste verdi. Da gir `np.argmin` den første av plassene som deler den.
