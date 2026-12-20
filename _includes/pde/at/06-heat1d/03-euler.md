### Løsning av systemet med Eulers metode

Vi vil finne temperaturen ved tidspunktene $t_n=n\Delta t$. La $\vec u_n$ være tilnærmingen til hele temperaturvektoren ved tiden $t_n$. Vi bruker $A=c^2L$ og antar at randverdiene og kildeleddet er konstante i tid. Da gir forlengs Euler

$$
\begin{aligned}
\vec u_{n+1}
&=\vec u_n+\Delta t\,(A\vec u_n-\vec F)\\
&=(I+\Delta t\, A)\vec u_n-\Delta t\,\vec F.
\end{aligned}
$$

Hvor stort tidssteg kan vi ta? Når $f=0$, kan vi skrive oppdateringen i ett punkt som

$$
u_i^{n+1}=r u_{i-1}^n+(1-2r)u_i^n+r u_{i+1}^n,\qquad
r=\frac{c^2\Delta t}{h^2}.
$$

For $0\leq r\leq 1/2$ er den nye temperaturen et vektet gjennomsnitt. Ved $r=1/2$ får vi akkurat gjennomsnittet av de to naboene. Vi har dermed en enkel tilstrekkelig betingelse for stabilitet,

$$
\Delta t\leq\frac{h^2}{2c^2}.
$$

Halverer vi romsteget, blir denne grensen for tidssteget fire ganger så liten. Tar vi for store tidssteg, kan små feil som skifter fortegn fra punkt til punkt, vokse raskt.

Med baklengs Euler bruker vi temperaturen ved slutten av tidssteget i høyresiden. Da får vi

$$
\begin{aligned}
\vec u_{n+1}&=\vec u_n+\Delta t\,(A\vec u_{n+1}-\vec F),\\
(I-\Delta t\, A)\vec u_{n+1}&=\vec u_n-\Delta t\,\vec F.
\end{aligned}
$$

Vi må løse et lineært system i hvert steg. Så lenge $A$ og $\Delta t$ er konstante, kan vi faktorisere matrisen én gang og bruke faktoriseringen om igjen. Baklengs Euler er stabil for alle positive tidssteg i dette problemet. Vi trenger fortsatt små nok tidssteg for å beskrive avkjølingen nøyaktig.

### Avkjøling med faste temperaturer i endepunktene

Vi løser

$$
u_t = u_{xx},\quad 0<x<1,\qquad
u(0,t)=u(1,t)=0,\qquad u(x,0)=\sin(\pi x).
$$

Her kjenner vi også den eksakte løsningen $u(x,t)=e^{-\pi^2t}\sin(\pi x)$. Legg merke til at profilen beholder formen mens høyden avtar.

I figuren til venstre bruker vi forlengs Euler med 1000 tidspunkter, altså 999 steg. Til høyre ser vi hva som skjer med en liten feil som veksler mellom $10^{-6}$ og $-10^{-6}$ langs staven. Tar vi differansen $\vec e$ mellom to løsninger av samme system, faller $\vec F$ bort. Vi kan derfor følge feilen ved å løse $d\vec e/dt=A\vec e$.

**Før du kjører.** Finn `for r in [0.44, 0.60]`. Hvilken av de to feilkurvene tror du vokser? Bruk stabilitetsgrensen til å begrunne svaret.

```{.pyodide-python}
#| label: pde-heat1d-euler-stability
import numpy as np
import matplotlib.pyplot as plt

# Vi har m indre punkter og to endepunkter.
m = 20
x = np.linspace(0, 1, m + 2)
h = x[1] - x[0]

c = 1.0  # diffusjonskoeffisienten er c**2
a = 0.0  # temperatur ved x = 0
b = 0.0  # temperatur ved x = 1

# L tilnærmer den andrederiverte på de indre punktene.
L = (1 / h**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)
A = c**2 * L

# I systemet u' = A @ u - F trekker vi fra F.
def f(x):
    return 0.0 * x

F = np.broadcast_to(f(x[1:-1]), (m,)).astype(float)
F[0] -= c**2 * a / h**2
F[-1] -= c**2 * b / h**2

def euler(g, u0, t0, t1, N):
    """Løs u' = g(u,t) med forlengs Euler ved N tidspunkter."""
    t = np.linspace(t0, t1, N)
    dt = t[1] - t[0]
    u = np.zeros((N, u0.size))
    u[0] = u0

    for i in range(N - 1):
        u[i + 1] = u[i] + dt * g(u[i], t[i])

    return u, t

def g(u, t):
    return A @ u - F

# Vi regner ut temperaturen i de indre punktene.
u0 = np.sin(np.pi * x[1:-1])
u, t = euler(g, u0, 0.0, 1.0, 1000)

# Når vi tegner staven, tar vi med begge endene.
def profil(i):
    return np.concatenate(([a], u[i], [b]))

dt = t[1] - t[0]
print("dt =", dt)
print("r =", c**2 * dt / h**2)
print("Maksverdi ved start:", np.max(u[0]))
print("Maksverdi ved slutt:", np.max(u[-1]))

fig, (stav, feil) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
for i in [50, 100, 200]:
    stav.plot(x, profil(i), label=f"t = {t[i]:.3f}")

stav.set_xlabel("x")
stav.set_ylabel("u(x,t)")
stav.set_title("Temperatur langs staven")
stav.legend()

# Se på hvordan en liten feil utvikler seg i 50 steg.
def endring_av_feil(e, t):
    return A @ e

e0 = 1e-6 * (-1.0)**np.arange(m)
for r in [0.44, 0.60]:
    dt_test = r * h**2 / c**2
    e, _ = euler(endring_av_feil, e0, 0.0, 50 * dt_test, 51)
    maksfeil = np.max(np.abs(e), axis=1)
    feil.semilogy(maksfeil, label=f"r = {r:.2f}")

feil.set_xlabel("Antall tidssteg")
feil.set_ylabel("Største absolutte feil")
feil.set_title("Samme startfeil, ulike tidssteg")
feil.legend()
plt.show()
```

Stemte det du ventet? Prøv også $r=1/2$ ved å legge til `0.50` i listen. Den loddrette aksen til høyre er logaritmisk. Fra $10^{-6}$ til $10^{-4}$ har feilen blitt hundre ganger så stor.
