### Tre kanter ved referansetemperaturen

Vi venter til temperaturen står stille i en kvadratisk plate uten indre varmekilder. Nå er både $x$ og $y$ posisjoner mellom 0 og 1. **Laplaces ligning** er

$$
u_{xx}+u_{yy}=0.
$$

Som for staven er $u$ forskjellen fra referansetemperaturen. Vi holder $u=0$ langs $x=0$, $y=0$ og $y=1$. Denne gangen legger vi den varierende profilen på høyre kant, $u(1,y)=g(y)$. Har du regnet på en plate med en sinuskurve langs øvre kant, kan du sammenligne retningen inn i platen i de to forsøkene. Her er det ingen tid i ligningen. Den samme ligningen beskriver også elektrisk potensial i et område uten ladning.

### Gå fra kanten og innover

For $g(y)=\sin(n\pi y)$ prøver vi $u_n=X_n(x)\sin(n\pi y)$. Da må $X_n''=(n\pi)^2 X_n$ slik at de to andrederiverte opphever hverandre. Vi trenger $X_n(0)=0$ og $X_n(1)=1$. Med $\sinh z=(e^z-e^{-z})/2$ får vi

$$
X_n(x)=\frac{\sinh(n\pi x)}{\sinh(n\pi)}.
$$

For en hel sinusrekke langs kanten er løsningen $\sum_{n=1}^\infty b_n X_n(x)\sin(n\pi y)$. Prøv den samme blandingen som for strengen, denne gangen langs høyre kant.

```{pyodide-python}
#| label: fourier-plate
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(0, 1, 151)
x, y = np.meshgrid(akse, akse)

def ledd(n):
    k = n*np.pi
    return np.sinh(k*x)/np.sinh(k) * np.sin(k*y)

u = ledd(4) - 3*ledd(1)
fig, ax = plt.subplots(figsize=(5, 4))
bilde = ax.imshow(u, origin="lower", extent=(0, 1, 0, 1), cmap="inferno")
fig.colorbar(bilde, ax=ax, label="Temperaturforskjell")
ax.set(xlabel="x", ylabel="y")
plt.show()
```

Se langs høyre kant før du flytter blikket mot midten. Den korte bølgen merkes mest nær kanten. Prøv å tegne bare `ledd(4)` og deretter bare `ledd(1)`. Sjekk at temperaturforskjellen fortsatt er null på de tre andre kantene.
