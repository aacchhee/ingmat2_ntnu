### Et klapp kommer senere

En forsinkelse $d>0$ gir $g(t)=f(t-d)$. Bytt variabel til $\tau=t-d$ i integralet. Siden $t=\tau+d$, får vi faktoren $e^{-j\omega d}$ utenfor integralet. Det gir **andre skiftteorem**
$$
f(t-d)\longleftrightarrow e^{-j\omega d}F(\omega).
$$

Faktoren har lengde 1. Den endrer fase med $-\omega d$ radianer. Dermed kan ikke størrelsen alene fortelle hvilken mikrofon som mottok klappet først.

En puls med høyde 2 fra 2 til 4 er $2p(t-3)$. Vi flytter **midten** av pulsen tre enheter. Transformen er $2e^{-3j\omega}P(\omega)$. Et annet eksempel er $u(t-2)e^{-(t-2)}$. Her er hele den avtakende kurven flyttet to enheter. Transformen blir $e^{-2j\omega}/(1+j\omega)$.

### Se på to deler av samme svar

```{.pyodide-python}
#| label: fourier-convolution-delay-magnitude-phase
import numpy as np
import matplotlib.pyplot as plt

d = 2
w = np.linspace(-6, 6, 601)
F_verdier = 1/(1+1j*w)
G_verdier = np.exp(-1j*w*d)*F_verdier
fig, (topp, bunn) = plt.subplots(2, 1, figsize=(6, 4), sharex=True)
topp.plot(w, abs(F_verdier), label="Før")
topp.plot(w, abs(G_verdier), "--", label="Etter")
topp.set_ylabel("Amplitude")
topp.legend()
bunn.plot(w, F_verdier.real)
bunn.plot(w, G_verdier.real, "--")
bunn.set(xlabel="Vinkelfrekvens", ylabel="Realdel")
plt.show()
print("Største forskjell i amplitude:", max(abs(abs(G_verdier)-abs(F_verdier))))
```

Øverst ligger kurvene oppå hverandre. Forskjeller rundt $10^{-16}$ skyldes avrunding. Nederst ser vi at realdelen har endret seg. Prøv `d = 0` som kontroll.
