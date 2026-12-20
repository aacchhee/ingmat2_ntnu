I [innføringen](pde-01-solutions.qmd#transport) kalte vi ligningen

$$
u_x = u_y
$$

for en transportligning. Når vi bruker tiden $t$ i stedet for $y$, kan vi skrive ligningen som $u_t=u_x$. Vi skal nå studere den mer generelle ligningen

$$
u_t + a u_x = 0
$$

for en konstant $a$. Legg merke til fortegnet. I [1.2](pde-01-solutions.qmd#transport) skrev vi $u_t=c u_x$. Flytter vi alt over på venstre side, ser vi at $a=-c$.

Med konstant hastighet kan vi også skrive ligningen som $u_t+(au)_x=0$. Dette er et eksempel på en [bevaringslov](pde-04-waves.qmd#conservation) med fluks $au$.

### Oppgave om transport med konstant hastighet

Sjekk med derivasjon at $u(x,t) = g(x-at)$ løser ligningen
$$
u_t + a u_x = 0
$$
for enhver deriverbar funksjon $g$ av én variabel.

**Hint.** Sett $s=x-at$. Hold først $x$ fast, deretter $t$. Kjerneregelen for én variabel gir $u_t=-a g'(s)$ og $u_x=g'(s)$. Hva blir summen $u_t+a u_x$?

### Transport av en gitt startprofil

Anta at vi har en initialbetingelse av formen $u(x,0) = f(x)$.

Setter vi $t=0$ i løsningen $u(x,t)=g(x-at)$, får vi $u(x,0)=g(x)$. Dermed må $g=f$, og den analytiske løsningen blir

$$
u(x,t) = f(x-at)
$$

Hva betyr det? Punktet som startet ved $x_0$, ligger ved $x=x_0+at$ etter tiden $t$. Profilen flytter seg mot høyre når $a>0$ og mot venstre når $a<0$. Kjør de to første vinduene med $a=1$. Hvor langt vil en topp flytte seg på én tidsenhet?

```{.pyodide-python}
#| label: pde-transport-initial-profile
import numpy as np
import matplotlib.pyplot as plt

# Bruk NumPy-funksjoner som kan ta imot alle x-verdiene på én gang.
def f(x):
    return np.sin(x)

# vi lager verdiene av x og t
x = np.arange(0, 2*np.pi, 0.01)
t = np.arange(0, 2*np.pi, 0.05)

# vi lager rutenettet
X, T = np.meshgrid(x, t)

# vi regner ut funksjonen på rutenettet
a = 1   # hastighet
# Bruk hele rutenettet også hvis f gir én konstant verdi.
u = np.broadcast_to(f(X - a*T), X.shape)

# vi plotter løsningen for tid t = 0
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, u[0, :])
ax.set_xlabel("x")
ax.set_ylabel("u(x, 0)")
ax.set_title("Startprofil ved t = 0")

plt.show()
```

Den røde kurven viser startprofilen. Hvilken vei går den blå kurven hvis du endrer bare `a = 1` til `a = -1` i det første vinduet? Kjør begge vinduene igjen. Sett så `a = 1` tilbake og kjør det første vinduet før du tegner nivåkurvene. Du kan også prøve å doble utslaget med `return 2*np.sin(x)`.

```{.pyodide-python}
#| label: pde-transport-exact-animation
# Kjør først vinduet som beregner u fra startprofilen f.
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# vi lager én figur for animasjonen
fig, ax = plt.subplots(figsize=(6, 4))

# vi setter faste aksegrenser
ax.set_xlim(x[0], x[-1])
margin = 0.05 * np.ptp(u) if np.ptp(u) > 0 else 0.1
ax.set_ylim(np.min(u) - margin, np.max(u) + margin)
ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")
ax.set_title("Transport av startprofil", loc="left")
tid = ax.set_title("", loc="right")

# rød kurve: startprofil f(x)
ax.plot(x, u[0, :], color="red", linestyle="--", label="f(x) (startprofil)")

# blå kurve: initialplott av løsningen for tid t = 0
line, = ax.plot(x, u[0, :], color="blue", label="u(x,t)")

fig.subplots_adjust(bottom=0.25)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.19), ncol=2)

# oppdater plottet for andre tider t_i
def animate(i):
    line.set_ydata(u[i, :])
    tid.set_text(f"t = {t[i]:.2f}")
    return line, tid

# animasjon
# interval bestemmer hvor fort det vises
# frames angir hvor mange tider t_i som inngår
ani = animation.FuncAnimation(
    fig,
    animate,
    frames=t.size,
    interval=20,
    blit=False
)

# Vis animasjonen i både Jupyter og nettleseren.
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```

Følg linjen $x-at=x_0$ i $(x,t)$-planet. Langs denne linjen er $u(x,t)=f(x_0)$ konstant. Slike linjer kalles **karakteristikker**. En og samme funksjonsverdi kan forekomme på flere karakteristikker. For eksempel har sinusprofilen mange nullpunkter.

Følg den svarte, stiplede linjen i konturplottet ned til $t=0$. Hvor startet signalet? Noen linjer fortsetter ut av figuren. Her kjenner vi startprofilen på hele tallinjen. Hva må vi vite hvis vi bare kjenner den på et intervall?

```{.pyodide-python}
#| label: pde-transport-characteristic-lines
# Bruk rutenettet og løsningen fra det første kodevinduet.
import matplotlib.pyplot as plt

# konturplott av løsningen u(x,t)
fig, ax = plt.subplots(figsize=(6, 4))

if np.ptp(u) > 0:
    cont = ax.contour(X, T, u, levels=20)
    fig.colorbar(cont, ax=ax, label="u(x,t)")
else:
    ax.set_title(f"Konstant verdi u = {u[0, 0]}")

# Startpunkt på den synlige delen av x-aksen.
x0 = 1.0
ax.plot(x0 + a*t, t, "k--", label="Karakteristikk")
ax.set_xlim(x[0], x[-1])
ax.set_ylim(t[0], t[-1])
ax.set_xlabel("x")
ax.set_ylabel("t")
ax.legend(loc="upper right")

plt.show()
```
