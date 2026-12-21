### Hvor forsvinner toppen?

Vi tar en 10 cm lang stav. Endene holdes på 20 °C. I midten er temperaturen 80 °C ved start. Vi har nå 11 målepunkter. Hvilke to punkter blir først varmere?

Kjør animasjonen. Det er nok å følge de første linjene ned til `bilder.append`. Resten av koden viser temperaturene som en film. Prøv også `r = 0.1`. Her beholder vi tidssteget på ett sekund og endrer materialet slik at varmen sprer seg saktere.

```{.pyodide-python}
#| label: pde-rod-hot-spot-animation
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = list(range(11))
u = [20, 20, 20, 20, 20, 80, 20, 20, 20, 20, 20]
r = 0.25
dt = 1
bilder = [u]
for steg in range(40):
    ny_rad = u.copy()
    for i in range(1, 10):
        ny_rad[i] = u[i] + r*(u[i-1]-2*u[i]+u[i+1])
    u = ny_rad
    bilder.append(u)

# Tegn kurvene på samme akser gjennom hele forsøket
fig, ax = plt.subplots(figsize=(6, 3))
linje, = ax.plot(x, bilder[0])
ax.set(xlabel="Sted (cm)", ylabel="Temperatur (°C)", ylim=(15, 85))
tittel = ax.set_title("")

def vis(j):
    linje.set_ydata(bilder[j])
    tittel.set_text(f"Tid {j*dt:.2f} s")  # :.2f gir to desimaler

ani = FuncAnimation(fig, vis, frames=len(bilder), interval=100)
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```

Ved første steg synker midtverdien fra 80 til 50. Begge naboene stiger fra 20 til 35. Senere blir kurven stadig flatere. Etter lang tid nærmer hele staven seg 20 grader, siden begge endene holdes der og vi ikke tilfører mer varme.

Prøv også å isolere begge endene. Ved en [isolert ende](pde-01-readings.qmd#initial-boundary) er $u_x=0$. Vi later da som om punktet utenfor enden har samme temperatur som naboen innenfor. For høyre ende gir det `ny_rad[10] = u[10] + 2*r*(u[9]-u[10])`. Legg inn denne linjen og en tilsvarende for venstre ende rett over `u = ny_rad`, med samme innrykk. Hvorfor nærmer staven seg ikke lenger 20 grader?
