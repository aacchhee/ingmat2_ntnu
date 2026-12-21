### Hva om platen også varmes innenfra?

En liten varmeovn tilfører varme ved $a$. Da må det strømme mer varme ut fra punktet enn inn fra naboene, selv når temperaturen er blitt konstant. Vi bruker **Poissons ligning** med fortegnet valgt slik at positiv $q$ beskriver oppvarming,

$$
-(u_{xx}+u_{yy})=q.
$$

Her er $q$ varmetilførselen skalert med materialets varmeledningsevne. Med våre enheter måles $q$ i °C/cm². Ganger vi differanseligningen med $h^2$, får vi

$$
4M=V+H+O+U+qh^2.
$$

Når $q=0$, får vi tilbake Laplaces ligning. Med $h=1$ cm og $q=15$ ved $a$ øker første høyreside fra 120 til 135. Ved $b$ er det ingen ovn.

### Flytt varmekilden

`imshow` gir hver temperatur en farge. Her tar vi med hele kanten. Rad 0 vises øverst, og kolonne 0 er lengst til venstre. Med `vmin=20` og `vmax=80` holder vi fargeskalaen fast fra 20 til 80 °C. Slik kan vi sammenligne kartene direkte når vi flytter varmekilden.

```{.pyodide-python}
#| label: pde-plate-move-source
import numpy as np
import matplotlib.pyplot as plt

q_a = 15
q_b = 0
A = [[4, -1], [-1, 4]]
a, b = np.linalg.solve(A, [120+q_a, 120+q_b])
print("Indre temperaturer:", a, b)

plate = [[20, 80, 80, 20],
         [20, a, b, 20],
         [20, 20, 20, 20]]
fig, ax = plt.subplots()
bilde = ax.imshow(plate, vmin=20, vmax=80, cmap="inferno")
fig.colorbar(bilde, ax=ax, label="Temperatur (°C)")
ax.set(xlabel="Kolonne", ylabel="Rad", xticks=[0, 1, 2, 3], yticks=[0, 1, 2])
plt.show()
```

Vi får $a=44$ og $b=41$. Den andre verdien har steget én grad selv om kilden ligger ved $a$. Sjekk at $4\cdot44-41=135$ og $4\cdot41-44=120$. Bytt om `q_a` og `q_b`. Hvilke to tall bør da bytte plass?

Øk varmetilførselen ved $a$ til $q_a=180$ og sett $q_b=0$. Kan en temperatur nå komme over 80 grader? Sjekk tallene i utskriften. Fargeskalaen i figuren stopper ved 80. Hva må du endre for å se forskjell på 80 og 88 grader?
