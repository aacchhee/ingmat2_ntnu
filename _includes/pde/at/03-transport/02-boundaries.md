### Signalet som kommer inn fra venstre

Her går signalet mot høyre ($a>0$). Vi kjenner startprofilen $f$ i intervallet og signalet $h$ som kommer inn fra venstre. Da får vi følgende problem.

$$
u_t+a u_x=0,\qquad 0<x<1,\quad t>0,
$$

$$
u(x,0)=f(x)\quad (0<x\leq 1),\qquad u(0,t)=h(t)\quad (t\geq 0).
$$

Følg signalet bakover fra $(x,t)$. Når $x<at$, treffer vi venstre rand til tiden $t-x/a$. Når $x>at$, treffer vi startprofilen i $x-at$. På skillelinjen $x=at$ velger vi verdien $h(0)$. Dermed får vi

$$
u(x,t)=
\begin{cases}
h(t-x/a) & x\leq at,\\
f(x-at) & x>at.
\end{cases}
$$

I forsøket under er $f(x)=\sin x$ og $h(t)=2+\sin t$. I koden kaller vi $h$ for `randverdi`. Da er $f(0)=0$ og $h(0)=2$. Spranget mellom dem forplanter seg langs $x=at$. På hver side kan vi kontrollere ligningen ved å derivere. På selve linjen er løsningen diskontinuerlig. Vi får likevel en **svak løsning** fordi [bevaringsloven](pde-04-waves.qmd#conservation) med fluks $au$ holder også når spranget passerer gjennom et intervall.

### Oppgave om startverdier og randverdier

Når merker vi endringen midt på strekningen? Sett $x=1/2$ i $x=at$. Signalet når midten ved $t=1/(2a)$, altså $t=0{,}5$ når $a=1$. Finn punktet i figuren. Hvilken av de to funksjonene bestemmer verdien like før og like etter dette tidspunktet?

```{.pyodide-python}
#| label: pde-transport-boundary-values
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.sin(x)

# nytt rutenett
x = np.linspace(0, 1, 101)
t = np.linspace(0, 1, 101)
X, T = np.meshgrid(x, t)

# parametre
a = 1  # hastighet

# rand-/startfunksjoner
def randverdi(t):
    return 2 + np.sin(t)

# løsningen u(x,t)
def randlosning(x, t):
    return np.where(x > a*t, f(x - a*t), randverdi(t - x/a))

# vi beregner løsningen på rutenettet
V = randlosning(X, T)

# Vis verdiene uten å interpolere mellom de to sidene av spranget.
fig, ax = plt.subplots(figsize=(6, 4))
kart = ax.pcolormesh(X, T, V, shading="nearest")
ax.plot(a*t, t, "k--", label="x = at")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)

ax.set_xlabel("x")
ax.set_ylabel("t")

ax.legend(loc="upper left")
fig.colorbar(kart, ax=ax, label="u(x,t)")

plt.show()
```
