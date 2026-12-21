### Når noen punkter alltid står stille

Etter en refleksjon kan bølger som går hver sin vei, ligge oppå hverandre. Sinusformede bølger med samme amplitude og frekvens kan da danne en **stående bølge**. Vi prøver en løsning med fast form og varierende utslag,

$$
u(x,t)=A\sin(kx)\cos(\omega t).
$$

Deriverer vi to ganger i hver variabel, får vi $u_{xx}=-k^2u$ og $u_{tt}=-\omega^2u$. Bølgeligningen krever derfor $\omega=ck$ når vi velger positive verdier. Her er $\omega$ vinkelfrekvensen, målt i radianer per sekund.

Venstre ende står fast fordi $\sin(0)=0$. I høyre ende trenger vi $\sin(kL)=0$. Vi kan altså bare bruke bestemte bølgetall,

$$
k=\frac{p\pi}{L},\qquad p=1,2,3,\ldots
$$

Tallet $p$ teller halve bølgelengder langs strengen. Perioden er tiden for én hel svingning, $T=2\pi/\omega=2L/(pc)$. Punkter som alltid har utslag null, kalles **knutepunkter**. De ligger der $\sin(kx)=0$.

For A-strengen på en gitar er $L\approx0{,}65$ m og $c\approx143$ m/s. Med $p=1$ blir $1/T=c/(2L)\approx110$ svingninger per sekund, altså 110 Hz. Det er tonen vi hører. Mønstrene med $p=2$ og $p=3$ gir overtoner med to og tre ganger så høy frekvens.

### Samme streng, flere svingemønstre

Vi velger $L=10$ m, $c=1$ m/s, $A=2$ cm og $p=2$. Finn knutepunktene før du tegner. Hvilket punkt kan du følge for å måle perioden?

```{.pyodide-python}
#| label: pde-string-standing-patterns
import numpy as np
import matplotlib.pyplot as plt

L = 10
c = 1
p = 2
k = p*np.pi/L
T = 2*L/(p*c)
x = np.linspace(0, L, 201)
fig, ax = plt.subplots()
for t in [0, T/4, T/2]:
    u = 2*np.sin(k*x)*np.cos(c*k*t)
    ax.plot(x, u, label=f"{t:.2f} s")
ax.set(xlabel="Sted (m)", ylabel="Utslag (cm)")
ax.legend()
plt.show()
print("Periode i sekunder:", T)
```

Ved $t=T/4$ er hele strengen rett. Likevel er bare knutepunktene i ro. Deriver formelen med hensyn på $t$ og finn hastigheten ved $x=2{,}5$ m og $x=5$ m.

Kontroller fortegnet ved $x=2{,}5$ m. Der er $\sin(kx)=1$, og ved $t=T/4$ er $\sin(\omega t)=1$. Da er $u_t=-2\omega=-2\pi/5$ cm/s. Punktet beveger seg altså nedover. Ved $x=5$ m er hastigheten null. Prøv så $p=3$. Er midten fremdeles et knutepunkt?
