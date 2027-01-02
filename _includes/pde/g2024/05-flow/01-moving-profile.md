### Samme form på et nytt sted

For å vite når måleren bør varsle, må vi først vite når den sterkeste fargen kommer fram. Tenk deg at vi setter måleren ved 8 m. Røret er 10 m langt. Posisjonen $x$ måles fra venstre ende. Fargen er sterkest ved $x=2$ m når vi starter. Vi antar at alt vannet beveger seg mot høyre med samme hastighet $c=2$ m/s. Hvor langt har flekken igjen til måleren? Etter tre sekunder har toppen flyttet seg $2\cdot 3=6$ m og er ved $x=8$ m.

La $u(x,t)$ være fargestyrken. Skalaen går fra 0 for klart vann til 1 for den sterkeste fargen. Vi kaller fargestyrken ved start $f(x)$. For å finne fargen ved $x$ nå må vi spore vannet **bakover** til stedet det var ved start,

$$
u(x,t)=f(x-ct).
$$

For vann som kommer inn etter start, antar vi her at fargen er null. Vi setter derfor $f$ lik null også utenfor røret.

### Tegn start og slutt

Vi bruker en trekant som er null ved 1 og 3 m og har høyde 1 ved 2 m. `np.maximum` velger det største av to tall i hvert punkt. Slik unngår vi negative verdier utenfor trekanten.

```{.pyodide-python}
#| label: pde-flow-shifted-triangle
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.maximum(0, 1-abs(x-2))

c = 2
t = 3
x = np.linspace(0, 10, 201)
fig, ax = plt.subplots()
ax.plot(x, f(x), "--", label="Start")
ax.plot(x, f(x-c*t), label="Etter flytting")
ax.set(xlabel="Sted (m)", ylabel="Fargestyrke")
ax.legend()
plt.show()
```

Prøv `t = 4`. Toppen er nå ved høyre ende. Et halvt sekund senere er hele flekken ute. Vi skal la fargen passere utløpet. Setter vi fargen der til null hele tiden, mister vi blant annet toppen ved fire sekunder.
