### En profil som flytter seg

Hvorfor kaller vi ligningen i eksempel 2 for en *transportligning*?

La $y$ måle tid og kall variabelen $t$. Vi skriver $u(x,t)$ for verdien ved posisjon $x$ og tid $t$. Da er $u_t$ endringen per tidsenhet på et fast sted, mens $u_x$ er stigningen langs profilen ved et fast tidspunkt. Vi tar også med en konstant $c$. For $c=1$ får vi tilbake ligningen i eksempel 2.

$$
\frac{\partial u}{\partial t} = c\frac{\partial u}{\partial x}, \quad u(x,0) = g(x)
$$

For en deriverbar startprofil $g$ er løsningen $u(x,t)=g(x+ct)$.

Følg et punkt på profilen som startet ved $x_0$. Vi finner det igjen der $x+ct=x_0$, altså ved $x=x_0-ct$. Hastigheten er dermed $-c$ og farten er $|c|$. Når $c>0$, flytter profilen seg mot venstre.

### Oppgave om bevegelsesretning

Hvor er toppen som startet ved $x_0=\pi/2$ når $t=1$ og $c=1$? Regn ut posisjonen før du starter animasjonen.

### Animasjon av en profil i bevegelse

Vi tegner profilen ved en rekke tidspunkter med $g(x)=\sin x$ og $c=1$. Kjør først hele vinduet. Bytt så bare `+` med `-` i `u = np.sin(X + T)`. Hvilken vei går toppen nå?

**Slik leser du animasjonen.** Rad `i` i tabellen `u` viser hele profilen ved tiden `t[i]`. I `u[i, :]` betyr `:` alle kolonnene. `ax.plot` tegner rad 0. Matplotlib kaller så `animate(i)` for hvert bilde for å bytte ut høydene på kurven og vise tiden med to desimaler.

```{.pyodide-python}
#| label: pde-solutions-moving-profile
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# vi lager verdiene av x og t som vi skal bruke
x = np.arange(0, 2*np.pi, 0.01)
t = np.arange(0, 5, 0.05)

# vi lager rutenettet
X, T = np.meshgrid(x, t)

# vi regner ut funksjonen på rutenettet
u = np.sin(X + T)

# Lag figuren som skal animeres.
fig, ax = plt.subplots(figsize=(6, 4))

# vi setter faste aksegrenser slik at grafen ikke skalerer seg selv
ax.set_xlim(0, 2*np.pi)
ax.set_ylim(-1.1, 1.1)
ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")

# initialplott, for tid t = 0
line, = ax.plot(x, u[0, :], color="blue")
tid = ax.set_title("t = 0.00")

# funksjon som oppdaterer grafen for hvert tidssteg
def animate(i):
    line.set_ydata(u[i, :])
    tid.set_text(f"t = {t[i]:.2f}")
    return line, tid

# vi lager animasjonen
# interval bestemmer hvor fort det vises
# frames angir hvor mange tider t_i som inngår
ani = animation.FuncAnimation(
    fig,
    animate,
    frames=t.size,
    interval=20,
    blit=False    # Tegn både kurven og tidsangivelsen på nytt.
)

# Vis animasjonen i både Jupyter og nettleseren.
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```
